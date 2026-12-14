"""Create or verify a local SHA-256 manifest. No file contents embedded."""
from pathlib import Path
import argparse, hashlib, json, sys

def snapshot(root, names):
    files={}
    for name in names:
        p=(root/name).resolve(strict=True)
        key=p.relative_to(root).as_posix()
        if not p.is_file() or p.name.lower() in ['auth.json','.env'] or '.git' in p.parts:
            raise ValueError('not a checkpoint input: '+key)
        with p.open('rb') as f: files[key]=hashlib.file_digest(f,'sha256').hexdigest()
    return files

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['save','check'])
    ap.add_argument('root',type=Path)
    ap.add_argument('manifest',type=Path)
    ap.add_argument('files',nargs='*')
    a=ap.parse_args()
    root=a.root.resolve(strict=True)
    if a.mode=='save':
        if not a.files:ap.error('provide at least one relative input')
        data=snapshot(root,a.files)
        with a.manifest.open('x',encoding='utf8') as f:json.dump({'version':1,'sha256':data},f,indent=2)
    else:
        if a.files:ap.error('check reads inputs from the manifest')
        obj=json.loads(a.manifest.read_text('utf8'))
        if not isinstance(obj,dict) or obj.get('version')!=1 or not isinstance(obj.get('sha256'),dict) or not obj['sha256']:
            raise ValueError('invalid manifest')
        data=obj['sha256']
        if any(Path(k).is_absolute() or '..' in Path(k).parts or Path(k).drive for k in data):raise ValueError('unsafe path')
        now=snapshot(root,data)
        changed=[k for k,v in data.items() if v!=now.get(k)]
        if changed:raise ValueError('changed: '+', '.join(changed))
    print(a.mode,len(data),'OK')
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,TypeError) as e:
        print(str(e),file=sys.stderr);sys.exit(2)
