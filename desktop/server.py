"""MCP adapter. HTTP responses carry private file bytes in view metadata."""
import tempfile, sys, os, base64, json, contextlib, io
from pathlib import Path
from typing import Annotated
from mcp.server.fastmcp import FastMCP
from mcp.types import CallToolResult, TextContent, ToolAnnotations
from engine import CAT, Diagram, Model, Revision, Format, Field, balance, render, ROOT

HTTP='--http' in sys.argv
app=FastMCP('PFD Generator',host=os.getenv('PFD_BIND','127.0.0.1'),
            port=int(os.getenv('PFD_PORT','8000')),stateless_http=True,json_response=True)
URI='ui://engineering/viewer-v1.html'
meta={'ui':{'resourceUri':URI},'openai/outputTemplate':URI}
read=ToolAnnotations(readOnlyHint=True,openWorldHint=False)
create=ToolAnnotations(readOnlyHint=False,destructiveHint=False,openWorldHint=False,idempotentHint=False)
Formats=Annotated[list[Format],Field(min_length=1,max_length=6)]

class Report(Model):
    warnings:list[str]
    crossings:list[tuple[int,int,float,float]]
    residual_kg_h:dict[str,float|None]
    diagram:Diagram
    files:dict[str,str]={}

Result=Annotated[CallToolResult,Report]

@app.resource(URI,mime_type='text/html;profile=mcp-app',meta={'ui':{'csp':{'connectDomains':[],'resourceDomains':[]}}})
def viewer()->str:
    return (ROOT/'viewer.html').read_text(encoding='utf8')

@app.tool(annotations=read)
def list_symbols(category:str='')->dict[str,list[str]]:
    """List symbol names by category. Leave blank for all."""
    out={}
    for name,row in CAT.items():
        if not category or row['category']==category:
            out.setdefault(row['category'],[]).append(name)
    return out

@app.tool(annotations=read)
def get_symbol_details(name:str)->dict[str,object]:
    """Get connection port names and 100-unit coordinates before wiring."""
    if name not in CAT: raise ValueError('Unknown symbol. Use list_symbols.')
    return CAT[name]

@app.tool(annotations=read)
def check_mass_balance(diagram:Diagram)->dict[str,float|None]:
    """Steady-state total incoming minus outgoing kg/h per unit. Null means incomplete."""
    return balance(diagram)

def draw(diagram,formats,validate=False):
    wanted=list(dict.fromkeys(['svg','json',*formats]))
    with contextlib.ExitStack() as stack:
        folder=Path(stack.enter_context(tempfile.TemporaryDirectory()) if HTTP or validate else tempfile.mkdtemp(prefix='pfd-'))
        with contextlib.redirect_stdout(io.StringIO()) as log:
            result=render(diagram,folder,wanted)
        if log.getvalue():result['warnings'].append(log.getvalue())
        blobs={}
        files={}
        for fmt in wanted:
            file=folder/('diagram.'+fmt)
            blobs[fmt]=base64.b64encode(file.read_bytes()).decode('ascii')
            if not validate: files[fmt]=file.name if HTTP else str(file)
        report=Report(**result,files=files).model_dump(mode='json')
        summary={k:v for k,v in report.items() if k!='diagram'}
        return CallToolResult(content=[TextContent(type='text',text=json.dumps(summary))],
            structuredContent=report,_meta={'files':blobs,'catalogue':list_symbols()})

@app.tool(meta=meta,annotations=read)
def validate_diagram(diagram:Diagram)->Result:
    """Check endpoints, drafting collisions, line crossings and mass residuals."""
    return draw(diagram,[],True)

@app.tool(meta=meta,annotations=create)
def revise_diagram(diagram:Diagram,revision:Revision,formats:Formats=['svg'])->Result:
    """Submit the edited full diagram and append its revision record."""
    new=diagram.model_dump()
    if not new['revisions']:
        p=diagram.project
        new['revisions'].append(dict(rev=p.revision,date=p.date,change=p.status,drawn=p.drawn,checked=p.checked,approved=p.approved))
    if revision.rev==diagram.project.revision: raise ValueError('Choose a new revision ID')
    new['revisions'].append(revision.model_dump())
    new['project'].update(revision=revision.rev,date=revision.date,drawn=revision.drawn,
                          checked=revision.checked,approved=revision.approved)
    return draw(Diagram.model_validate(new),formats)

def register(name,kind=None):
    @app.tool(name=name,description='Render conceptual '+(kind or 'engineering diagram')+
              '. Always returns SVG and editable JSON. Optional PDF, PNG, VSDX and Python.',meta=meta,annotations=create)
    def generate(diagram:Diagram,formats:Formats=['svg'])->Result:
        data=diagram.model_dump()
        if kind:data['kind']=kind
        return draw(Diagram.model_validate(data),formats)

for kind in ('PFD','PID','BFD','UFD'): register('generate_'+kind.lower(),kind)
register('generate_diagram')
register('export_diagram')

if __name__=='__main__': app.run(transport='streamable-http' if HTTP else 'stdio')


