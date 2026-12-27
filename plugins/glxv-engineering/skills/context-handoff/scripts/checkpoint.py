"""Create or verify a local SHA-256 manifest. No file contents embedded."""
from pathlib import Path
import re
import argparse, hashlib, json, sys

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate manifest key')
    return obj


def private_path(path):
    lower = path.name.casefold()
    return (lower in {'.env', 'auth.json', 'credentials.json', '.npmrc',
                      'id_ed25519', 'id_rsa', 'id_dsa', 'id_ecdsa'}
            or lower.startswith('.env.')
            or lower.endswith(('.key', '.p12', '.pfx', '.pem', '.kdbx', '.token'))
            or any(part.casefold() in {'.git', 'secrets'} for part in path.parts))


def snapshot(root, names):
    files={}
    for name in names:
        if Path(name).anchor or '..' in Path(name).parts:
            raise ValueError('expected a relative path inside root')
        if private_path(Path(name)):
            raise ValueError('private checkpoint input')
        p=(root/name).resolve(strict=True)
        key=p.relative_to(root).as_posix()
        if private_path(Path(key)) or not p.is_file() or key in files:
            raise ValueError('invalid checkpoint input')
        with p.open('rb') as f: files[key]=hashlib.file_digest(f,'sha256').hexdigest()
    return files

def main():
    ap=argparse.ArgumentParser(description=("Crie ou confira um manifesto SHA-256 local sem incorporar conteúdo dos arquivos." if _PT else __doc__))
    ap.add_argument('mode',choices=['save','check'])
    ap.add_argument('root',type=Path)
    ap.add_argument('manifest',type=Path)
    ap.add_argument('files',nargs='*')
    a=ap.parse_args()
    root=a.root.resolve(strict=True)
    if a.mode=='save':
        if not a.files:ap.error(("informe ao menos uma entrada relativa" if _PT else "provide at least one relative input"))
        data=snapshot(root,a.files)
        with a.manifest.open('x',encoding='utf8') as f:json.dump({'version':1,'sha256':data},f,indent=2)
    else:
        if a.files:ap.error(("check lê as entradas do manifesto" if _PT else "check reads inputs from the manifest"))
        obj=json.loads(a.manifest.read_text('utf8'), object_pairs_hook=unique)
        if not isinstance(obj,dict) or type(obj.get('version')) is not int or obj['version']!=1 or not isinstance(obj.get('sha256'),dict) or not obj['sha256']:
            raise ValueError('invalid manifest')
        data=obj['sha256']
        if any(Path(k).is_absolute() or '..' in Path(k).parts or Path(k).drive for k in data):raise ValueError('unsafe path')
        if any(not isinstance(v,str) or not re.fullmatch('[0-9a-f]{64}',v) for v in data.values()):
            raise ValueError('invalid SHA-256')
        now=snapshot(root,data)
        changed=[k for k,v in data.items() if v!=now.get(k)]
        if changed:raise ValueError('changed: '+', '.join(changed))
    print(a.mode,len(data),'OK')
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,TypeError) as e:
        print(str(e),file=sys.stderr);sys.exit(2)
