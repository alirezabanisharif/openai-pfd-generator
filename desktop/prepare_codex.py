"""Stage a local marketplace using this interpreter. Never edits the user's configuration."""
from pathlib import Path
import json,shutil,sys,tempfile
ROOT=Path(__file__).resolve().parent
def stage(parent):
    parent=Path(parent).resolve()
    if parent.is_relative_to(ROOT): raise ValueError('Choose a directory outside the source tree')
    root=Path(tempfile.mkdtemp(prefix='engineering-',dir=parent))
    name='openai-pfd-generator'
    dest=root/'plugins'/name
    shutil.copytree(ROOT,dest,ignore=shutil.ignore_patterns('.git','.venv','venv','__pycache__','*.pyc','.github','*.bundle','*.zip'))
    for filename in ['.mcp.json','mcp.json']:
        path=dest/filename
        obj=json.loads(path.read_bytes())
        obj['mcpServers']['engineering'].update(command=sys.executable,args=[str(dest/'server.py')],cwd=str(dest))
        path.write_text(json.dumps(obj,indent=2),encoding='utf8')
    path=root/'.agents/plugins/marketplace.json'
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(dict(name='engineering-local',interface=dict(displayName='Engineering tools'),
        plugins=[dict(name=name,source=dict(source='local',path='./plugins/'+name),category='Productivity',
        policy=dict(installation='AVAILABLE',authentication='ON_INSTALL'))]),indent=2),encoding='utf8')
    return root

if __name__=='__main__':
    root=stage(sys.argv[1] if len(sys.argv)>1 else ROOT.parent)
    print(f'codex plugin marketplace add "{root}"')
    print('codex plugin add openai-pfd-generator@engineering-local')

