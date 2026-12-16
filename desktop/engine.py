"""Local deterministic drawing adapter. No user paths in the protocol."""
import re, base64, json, sys, io, contextlib, math
from pathlib import Path
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator
from PIL import Image

ROOT = Path(__file__).resolve().parent
LIB = ROOT/'skills/pfd-generator'
sys.path.insert(0,str(LIB/'scripts'))
import pfd_lib as lib

from symbols_embedded import SYMBOLS
CAT = {name:{k:v for k,v in row.items() if k!='svg'} for name,row in SYMBOLS.items()}
lib.PFD._symdb = CAT
lib.PFD._embedded_svg = {name:r['svg'] for name,r in SYMBOLS.items()}
for name,ports in [('block',dict(left=[0,50],right=[100,50],top=[50,22],bottom=[50,78])),
                   ('instrument',dict(left=[27,50],right=[73,50],top=[50,27],bottom=[50,73]))]:
    CAT[name]=dict(name=name,category='diagram',label=name.title(),ports=ports)

Tag=Annotated[str,Field(pattern=r'^[A-Za-z0-9_-]{1,16}$')]
Label=Annotated[str,Field(max_length=42,pattern=r'^[^\x00-\x1f]*$')]
Kind=Literal['PFD','PID','BFD','UFD']
Format=Literal['svg','pdf','png','vsdx','json','py']

class Model(BaseModel):
    model_config=ConfigDict(extra='forbid',allow_inf_nan=False)

class Project(Model):
    title:Label='Process overview'
    company:Label=''
    client:Label=''
    project:Label=''
    project_number:Label=''
    drawing_number:Label=''
    revision:Label='A'
    date:Label=''
    sheet:Label='1 / 1'
    status:Label='For review'
    drawn:Label=''
    checked:Label=''
    approved:Label=''
    logo_png:str=Field('',max_length=180000)

class Revision(Model):
    rev:Label
    date:Label=''
    change:Label
    drawn:Label=''
    checked:Label=''
    approved:Label=''

class Equipment(Model):
    tag:Tag
    symbol:Annotated[str,Field(pattern=r'^[a-z0-9_]{1,50}$')]
    label:Label=''
    x:int|None=Field(None,ge=55,le=1445)
    y:int|None=Field(None,ge=110,le=530)
    mirror:bool=False
    rotation:Literal[0,90,180,270]=0
    boundary:Literal['feed','product']|None=None
    dcs:bool=False

class Stream(Model):
    id:Tag
    source:Annotated[str,Field(max_length=60)]
    target:Annotated[str,Field(max_length=60)]
    kind:Literal['process','utility','signal']='process'
    kg_h:float|None=Field(None,ge=0,le=1e14)
    temperature_c:float|None=Field(None,ge=-273.15,le=1e6)
    bar_abs:float|None=Field(None,ge=0,le=1e7)
    mass_fractions:dict[Label,Annotated[float,Field(ge=0,le=1)]]=Field(default_factory=dict,max_length=50)
    loop:Tag|None=None
    line:Label=''

class Diagram(Model):
    kind:Kind='PFD'
    project:Project=Project()
    paper:Literal['A4','A3','A2','A1','A0']='A3'
    equipment:list[Equipment]=Field(min_length=1,max_length=15)
    streams:list[Stream]=Field(default_factory=list,max_length=24)
    assumptions:list[Label]=Field(default_factory=list,max_length=12)
    revisions:list[Revision]=Field(default_factory=list,max_length=50)

    @model_validator(mode='after')
    def integrity(self):
        nodes={e.tag:e for e in self.equipment}
        if len(nodes)!=len(self.equipment) or len({s.id for s in self.streams})!=len(self.streams):
            raise ValueError('Duplicate equipment tag or stream ID')
        for e in self.equipment:
            if e.symbol not in CAT: raise ValueError('Unknown symbol '+e.symbol)
            if (e.x is None)!=(e.y is None): raise ValueError('Supply both coordinates or neither')
            if e.symbol=='instrument' and not re.fullmatch(r'[A-Za-z]{1,5}-[0-9]{1,5}[A-Za-z]?',e.tag): raise ValueError('Use an instrument tag like FT-101')
            if self.kind=='BFD' and e.symbol!='block': raise ValueError('BFD uses block symbols')
        for s in self.streams:
            for endpoint,bad in [(s.source,'product'),(s.target,'feed')]:
                tag,_,port=endpoint.partition('.')
                if tag not in nodes or port not in CAT[nodes[tag].symbol]['ports']:
                    raise ValueError('Unknown endpoint '+endpoint+' (expected tag.port)')
                if nodes[tag].boundary==bad: raise ValueError('Reversed boundary '+tag)
            if s.source==s.target: raise ValueError('Identical endpoints')
            if s.mass_fractions and abs(sum(s.mass_fractions.values())-1)>1e-6:
                raise ValueError('Mass fractions must sum to one on '+s.id)
            if s.kind=='signal' and s.kg_h is not None: raise ValueError('Signals have no mass flow')
        if self.project.logo_png:
            raw=base64.b64decode(self.project.logo_png,validate=True)
            with Image.open(io.BytesIO(raw),formats=['PNG']) as im:
                if max(im.size)>1024: raise ValueError('Logo exceeds 1024 px')
                im.verify()
        return self

def balance(d):
    result={}
    for e in d.equipment:
        if e.boundary: continue
        incoming=[s.kg_h for s in d.streams if s.kind!='signal' and s.target.split('.')[0]==e.tag]
        outgoing=[s.kg_h for s in d.streams if s.kind!='signal' and s.source.split('.')[0]==e.tag]
        if e.symbol=='instrument' and not incoming and not outgoing: continue
        if incoming and outgoing and None not in incoming+outgoing:
            result[e.tag]=round(math.fsum(incoming)-math.fsum(outgoing),8)
        else: result[e.tag]=None
    return result

def render(spec,folder,formats=('svg','json')):
    d=spec.model_copy(deep=True)
    p=d.project
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    base=folder/'diagram'
    sheet=lib.PFD(1600,1132,text_scale=1)
    # Named ports must not slide along a flat edge during automatic alignment.
    sheet._pinned=lambda *args:True
    sheet.txt(48,62,p.title,24,weight='bold',fill=lib.PROC)
    sheet.txt(48,86,'   /   '.join(filter(None,[d.kind,p.project_number,p.project,p.client,p.status])),12)
    sheet.txt(1550,60,'CONCEPTUAL  /  QUALIFIED ENGINEERING REVIEW REQUIRED',12,anchor='end',fill=lib.RED)
    for x,label,col in [(1010,'Process',lib.PROC),(1140,'Utility','#137ca9'),(1250,'Signal','#695491')]:
        dash=' stroke-dasharray="5 3"' if label=='Signal' else ''
        sheet.add(f'<line x1="{x}" y1="81" x2="{x+32}" y2="81" stroke="{col}" stroke-width="2.5"{dash}/>')
        sheet.txt(x+40,85,label,11)
    sheet.txt(1550,85,'Diamond = stream no.',11,anchor='end')
    ports={}
    boxes={}
    warnings=[]
    if len(d.revisions)>2: warnings.append('Only the latest two revisions are shown. See JSON for history.')
    for field,limit in {'company':17,'revision':5,'date':15,'drawn':14,'approved':14,'sheet':10,'drawing_number':22}.items():
        if len(getattr(p,field))>limit: warnings.append('Check title block fit for '+field)
    if d.kind=='UFD':
        for s in d.streams:
            if s.kind=='process': s.kind='utility'
    used={pt.split('.')[0] for s in d.streams for pt in (s.source,s.target)}
    if len(d.equipment)>1:
        warnings.extend('Unconnected equipment '+e.tag for e in d.equipment if e.tag not in used)
    n=len(d.equipment)
    rows=math.ceil(n/5)
    cols=math.ceil(n/rows)
    for i,e in enumerate(d.equipment):
        if e.x is None:
            e.x=round(750+(i%cols-(cols-1)/2)*min(360,1360/max(cols-1,1)))
            e.y=round(315+(i//cols-(rows-1)/2)*200)
        x,y=e.x,e.y
        sheet.add(f'<g id="unit-{e.tag}">')
        if e.symbol in ('block','instrument'):
            if e.symbol=='block':
                sheet.add(f'<rect x="{x}" y="{y+22}" width="100" height="56" fill="#eef5fb" stroke="#154965" stroke-width="2"/>')
                sheet.txt(x+50,y+54,e.tag,12,anchor='middle',weight='bold')
                box=(x,y+22,x+100,y+78)
                sheet.obstacles.append(dict(box=box,kind='eq',sym='block',name=e.tag,mounted=False))
            else:
                sheet.instrument(x+50,y+50,*e.tag.split('-',1),dcs=e.dcs,r=23)
                sheet.obstacles.append(dict(box=(x+27,y+27,x+73,y+73),kind="eq",sym="instrument",name=e.tag,mounted=False))
            if e.rotation or e.mirror: raise ValueError('Rotate/mirror catalogue symbols only')
            pts={k:(x+a,y+b) for k,(a,b) in CAT[e.symbol]['ports'].items()}
        else:
            pts=sheet.place_symbol(e.symbol,x,y,100,flip=e.mirror,rotation=e.rotation)
            pts.pop('box',None)
        boxes[e.tag]=sheet.obstacles[-1]['box']
        ports.update({e.tag+'.'+k:v for k,v in pts.items()})
        sheet.add('</g>')
    def stub(pt):
        obj,side=sheet._owner(pt)
        if not obj:return None
        a,b,c,f=obj['box']
        return min(abs(pt[0]-a),abs(pt[0]-c),abs(pt[1]-b),abs(pt[1]-f))+sheet.ROUTE_MARGIN+3
    for i,s in enumerate(d.streams,1):
        a,b=ports[s.source],ports[s.target]
        signal=s.kind=='signal'
        color='#695491' if signal else '#137ca9' if s.kind=='utility' or d.kind=='UFD' else lib.PROC
        sheet.add(f'<g id="stream-{s.id}">')
        with contextlib.redirect_stdout(io.StringIO()) as log:
            pts=sheet.route(a,b,color=color,main=not signal,dash='7 5' if signal else None,start_run=stub(a),end_run=stub(b))
            sheet.wires[-1].update(source_box=boxes[s.source.split(".")[0]],target_box=boxes[s.target.split(".")[0]])
            if not signal: sheet.flag_on(pts,i,color)
        if log.getvalue(): warnings.append(log.getvalue().strip())
        if len(pts)<2 or pts[0]!=a or pts[-1]!=b: raise ValueError('Check routing for '+s.id)
        sheet.add('</g>')
    for e in d.equipment:
        if e.symbol in ('block','instrument'):
            if e.label: sheet.txt(e.x+50,e.y+101,e.label,11,anchor='middle')
        else: sheet.tag_auto({'box':boxes[e.tag]},e.tag,e.label,prefer=('below','above','right','left'))
    for start in range(0,len(d.streams),12):
        batch=d.streams[start:start+12]
        table=[('No. / ID',[f'{i+start+1} / {s.id}' for i,s in enumerate(batch)])]
        for label,key in [('Mass (kg/h)','kg_h'),('Temp (°C)','temperature_c'),('Pressure (bar a)','bar_abs'),('Line / loop','line')]:
            values=[(s.line or s.loop) if key=='line' else getattr(s,key) for s in batch]
            table.append((label,[str(v) if v is not None else '-' for v in values]))
            if any(len(str(v))>14 for v in values):warnings.append('Review table cell width for '+label)
        sheet.stream_table(table,y=683+start//12*105,row_h=18,size=10)
    logo=None
    if p.logo_png:
        logo=str(folder/'logo.png')
        with Image.open(io.BytesIO(base64.b64decode(p.logo_png))) as im: im.convert('RGBA').save(logo)
    sheet.title_block(p.title,p.drawing_number,p.revision,subtitle=p.client,date=p.date,doc_type=d.kind,
        created=p.drawn,approved=p.approved,sheet=p.sheet,company=p.company,logo=logo,project=p.project,
        revisions=[tuple(r.model_dump().values()) for r in d.revisions[-2:]] or [(p.revision,p.date,p.status,p.drawn,p.checked,p.approved)])
    sheet.txt(48,967,'ASSUMPTIONS  /  REVIEW NOTES',12,weight='bold')
    for i,line in enumerate(d.assumptions[:8]):
        sheet.txt(48+i//4*410,992+22*(i%4),line,11)
    if len(d.assumptions)>8:warnings.append('Remaining assumptions in JSON')
    if len(d.streams)>12 and len(d.revisions)>1:
        warnings.append('Check clearance between revision table and streams')
    issues=sheet.check(False)
    warnings.extend(issues)
    svg=str(base)+'.svg'
    sheet.save(svg,formats=(),qa=False)
    if 'pdf' in formats:lib.render_pdf_builtin(svg,str(base)+'.pdf',d.paper)
    if 'png' in formats:lib.render_png_builtin(svg,str(base)+'.png',4000)
    if 'vsdx' in formats:
        with contextlib.redirect_stdout(io.StringIO()) as log: lib.export_vsdx(svg,paper=d.paper)
        if log.getvalue():warnings.append(log.getvalue())
    raw=d.model_dump_json(indent=2)
    base.with_suffix('.json').write_text(raw,encoding='utf8')
    if 'py' in formats:
        base.with_suffix('.py').write_text("from engine import Diagram, render\nrender(Diagram.model_validate_json("+repr(raw)+"), 'regenerated', ['svg','pdf','png','vsdx','json'])\n",encoding='utf8')
    return dict(warnings=warnings,crossings=sheet.crossings(),residual_kg_h=balance(d),diagram=d.model_dump(mode='json'))

if __name__=='__main__':
    print(json.dumps(render(Diagram.model_validate_json(Path(sys.argv[1]).read_bytes()),sys.argv[2],['svg','pdf','png','vsdx','json','py']),indent=2))




