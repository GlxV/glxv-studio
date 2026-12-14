"""Offline structure, skill, reference and executable checks for GLXV Studio."""
import argparse,json,re,ast
from pathlib import Path
import yaml
from xml.etree import ElementTree

root=Path(__file__).resolve().parents[1]


def check(b,why):
    if not b:raise ValueError(why)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plugin',choices=['glxv-engineering','glxv-creative-studio'])
    ap.add_argument('--installed',type=Path,help='Codex plugins/cache/glxv-studio directory')
    args=ap.parse_args()
    catalog=json.loads((root/'.agents/plugins/marketplace.json').read_text('utf8'))
    check(catalog['name']=='glxv-studio','marketplace')
    check(len(set(p['name'] for p in catalog['plugins']))==len(catalog['plugins']),'duplicate plugin')
    names=set()
    for entry in catalog['plugins']:
        key=entry['name']
        if args.plugin and args.plugin!=key:continue
        plugin=(root/entry['source']['path']).resolve()
        check(plugin.is_relative_to(root) and plugin.is_dir(),str(plugin))
        manifest=json.loads((plugin/'.codex-plugin/plugin.json').read_text('utf8'))
        check(manifest['name']==key and re.fullmatch(r'\d+\.\d+\.\d+',manifest['version']),key)
        if args.installed:
            out=args.installed/key/manifest['version']
            for f in plugin.rglob('*'):
                if f.is_file() and '__pycache__' not in f.parts:
                    check((out/f.relative_to(plugin)).read_bytes()==f.read_bytes(),'cache drift '+str(f))
        if not key.startswith('glxv-'):continue
        check(manifest['skills']=='./skills/' and not any(k in manifest for k in ['hooks','mcpServers','apps']),key)
        check((plugin/manifest['interface']['logo']).read_bytes().startswith(b'\x89PNG'),key)
        ElementTree.parse(plugin/manifest['interface']['composerIcon'])
        skills=list((plugin/'skills').glob('*/SKILL.md'))
        check(len(skills)==(26 if key.endswith('engineering') else 7),str(len(skills))+' skills in '+key)
        for skill in skills:
            d=skill.parent

            body=skill.read_text('utf8')
            fm=yaml.safe_load(body.split('---',2)[1])
            check(bool(fm['description'].strip()) and fm['name']==d.name and d.name not in names,str(d))
            names.add(d.name)
            ui=yaml.safe_load((d/'agents/openai.yaml').read_text('utf8'))['interface']
            check(25<=len(ui['short_description'])<=64 and '$'+d.name in ui['default_prompt'],str(d)+' metadata')
            for url in re.findall(r'\]\(([^)\n]+)\)',body):
                if '://' in url or url.startswith('#'): continue
                target=(d/url.split('#')[0]).resolve()
                check(target.is_relative_to(plugin) and target.exists(),str(target))
            check(len(body)>300 and '[TODO' not in body,str(d)+' scaffold')
            for script in d.rglob('*.py'):ast.parse(script.read_text('utf-8-sig'),str(script))
        print(key,manifest['version'],len(skills),'skills OK')
    check(names,'no GLXV skills found')
if __name__=='__main__': main()
