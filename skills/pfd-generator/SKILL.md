---
name: pfd-generator
description: Use PFD Generator in ChatGPT to draw or revise conceptual PFD, BFD, P&ID and utility diagrams, including ethanol distillation, equipment symbols, stream tables and SVG, PDF or Visio output.
---

# PFD Generator

When a user asks for an export, use the available Python execution or data analysis tool to create actual files. Access to skill text, access to bundled files, and Python execution are separate capabilities. Missing scripts alone do not prevent generation. Never run user-provided code.

## Bundled ethanol distillation example

For the default ethanol example with SVG or PDF, run the complete self-contained Python block below directly in the host Python tool. It needs no package files, third-party modules, network or installation. Use a fresh writable output directory if needed. Do not stop at an inaccessible script path, reference diagram or read-only skill. If the code block is unavailable but Python is enabled, implement the same basis directly with Python vector drawing tools. Use eight streams in order: feed, pumped feed, overhead vapor, condensate, reflux, distillate, bottoms and pumped bottoms. Feed is 10000 kg/h at 20 wt% ethanol. Products are 90 and 0.1 wt%. Mass reflux ratio is 2.5. Include C-101, E-101, V-101, E-102 and P-101 to P-103. Utilities are omitted in the compact drawing.

Check both files exist, parse the SVG, and inspect PDF or preview when supported. Attach requested outputs as working file links. State the actual renderer used. The inline code checks total, ethanol, water and reflux balances, orthogonality, inter-route intersections and equipment interiors. It uses fixed routes and does not check all label clearances or perform process simulation. Report only completed checks. If Python/file creation is unavailable, state that limitation and offer the self-contained script. Do not claim execution or present a reference as a new export.

```python
from pathlib import Path
from math import sin,cos,pi
from html import escape
out=Path('/mnt/data') if Path('/mnt/data').is_dir() else Path.cwd()
base=out/'ethanol-column-pfd'
F=10000
D=F*(.2-.001)/(.9-.001)
B=F-D
flows=[F,F,3.5*D,3.5*D,2.5*D,D,B,B]
x=[20,20,90,90,90,90,.1,.1]
res=[F-D-B,.2*F-.9*D-.001*B,.8*F-.1*D-.999*B,flows[3]-flows[4]-D]
assert max(map(abs,res))<1e-6
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1200 849">']
pdf=['1 J 1 j']
navy='142f49'
teal='00796e'
blue='185eb0'
def color(c):
 return ' '.join('%.4f'%(k/255) for k in bytes.fromhex(c))
def path(p,c=navy,w=2):
 pts=' '.join('%g,%g'%a for a in p)
 svg.append(f'<polyline points="{pts}" fill="none" stroke="#{c}" stroke-width="{w}" stroke-linejoin="round"/>')
 pdf.append(f'{color(c)} RG {w} w '+' '.join('%g %g %s'%(a,849-b,'l' if i else 'm') for i,(a,b) in enumerate(p))+' S')
def label(a,b,s,n=15,c=navy):
 svg.append(f'<text x="{a}" y="{b}" font-family="Helvetica,Arial,sans-serif" font-size="{n}" fill="#{c}">{escape(str(s))}</text>')
 pdf.append(f'{color(c)} rg BT /F {n} Tf {a} {849-b} Td ({s}) Tj ET')
def box(a,b,r,t):
 path([(a,b),(r,b),(r,t),(a,t),(a,b)])
def ring(a,b,r):
 path([(a+r*cos(i*pi/24),b+r*sin(i*pi/24)) for i in range(49)])
box(18,18,1182,831)
label(46,60,'ETHANOL / WATER     DISTILLATION',28)
label(875,58,'PROCESS FLOW DIAGRAM    /    A3',16,teal)
path([(18,80),(1182,80)])
units=[(190,306,238,354),(380,195,470,485),(586,117,642,173),(785,115,935,175),(596,231,644,279),(565,510,705,570),(876,516,924,564)]
for a,b,r,t in units:
 if r-a==t-b:
  m=(a+r)//2
  y=(b+t)//2
  ring(m,y,m-a)
  if m==614:path([(a,y),(m-7,y-14),(m+7,y+14),(r,y)])
  else:
   k=-1 if m==620 else 1
   path([(m-10*k,y-13),(m+16*k,y),(m-10*k,y+13),(m-10*k,y-13)])
 else:box(a,b,r,t)
for y in range(216,480,26):path([(386,y),(464,y)],navy,1)
path([(785,150),(935,150)],teal)
path([(580,549),(600,529),(620,549),(640,529),(660,549),(687,529)])
for a,b,s in [(188,380,'P-101'),(330,181,'C-101'),(535,106,'E-101'),(835,105,'V-101'),(597,309,'P-102'),(607,594,'E-102'),(875,588,'P-103'),(48,290,'Feed'),(1030,303,'Distillate'),(1050,512,'Bottoms'),(490,389,'Boil-up'),(535,230,'Reflux')]:label(a,b,s)
routes=[[(48,330),(190,330)],[(238,330),(380,330)],[(425,195),(425,145),(586,145)],[(642,145),(785,145)],[(820,175),(820,255),(644,255)],[(596,255),(470,255)],[(905,175),(905,330),(1140,330)],[(425,485),(425,540),(565,540)],[(635,510),(635,410),(470,410)],[(705,540),(876,540)],[(924,540),(1140,540)]]
segments=[]
for i,p in enumerate(routes):
 c=teal if i in (4,5) else blue if i in (2,8) else navy
 for (a,b),(r,t) in zip(p,p[1:]):
  assert (a==r)!=(b==t)
  l,h,u,v=min(a,r),min(b,t),max(a,r),max(b,t)
  for L,H,U,V in units:assert u<=L or l>=U or v<=H or h>=V
  for j,L,H,U,V in segments:
   if j!=i:assert u<L or l>U or v<H or h>V
  segments.append((i,l,h,u,v))
 path(p,c,2.6)
 a,b=p[-1]
 k=1 if a>p[-2][0] else -1
 path([(a-11*k,b-5),(a,b),(a-11*k,b+5)],c)
for i,(a,b) in enumerate([(130,306),(305,306),(502,121),(711,121),(501,231),(992,306),(498,516),(991,516)]):
 ring(a,b,13)
 label(a-4,b+5,i+1,14,teal)
for y in (612,649,686,723):path([(40,y),(1160,y)],navy,1)
for j,row in enumerate([['STREAM']+list(range(1,9)),['Flow / kg per h']+[f'{v:.2f}' for v in flows],['Ethanol / wt %']+x]):
 for i,s in enumerate(row):label(52 if i==0 else 96+119*i,636+37*j,s,15,teal if not j else navy)
label(46,754,'Illustrative basis   /   Total condenser   /   Mass reflux ratio 2.5   /   Utilities omitted',16)
label(46,798,'CONCEPT ONLY    /    QUALIFIED ENGINEERING REVIEW REQUIRED',16,teal)
label(885,798,'PFD-500-001    /    REV A',18)
base.with_suffix('.svg').write_text('\n'.join(svg+['</svg>']),encoding='utf8')
stream='\n'.join(pdf)+'\n'
objs=['<< /Type /Catalog /Pages 2 0 R >>','<< /Type /Pages /Kids [3 0 R] /Count 1 >>','<< /Type /Page /Parent 2 0 R /MediaBox [0 0 1190.55 841.89] /Resources << /Font << /F 4 0 R >> >> /Contents 5 0 R >>','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>']
stream='0.992125 0 0 0.991625 0 0 cm\n'+stream
objs.append(f'<< /Length {len(stream)} >>\nstream\n'+stream+'endstream')
data='%PDF-1.4\n'
xref='xref\n0 6\n0000000000 65535 f \n'
for i,obj in enumerate(objs,1):
 xref+=f'{len(data):010d} 00000 n \n'
 data+=f'{i} 0 obj\n{obj}\nendobj\n'
data+=xref+f'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{len(data)}\n%%EOF\n'
base.with_suffix('.pdf').write_bytes(data.encode('ascii'))
print(base, 'balance residuals kg/h',res,'route segments checked',len(segments))

```

## Custom drawings and additional formats

Use the full engine for custom designs and other export formats when readable. For the extended ethanol example run scripts/ethanol.py with a writable output directory. If scripts cannot be read, use available Python tools to build the requested drawing directly from structured process data. Adapt the drawing primitives above, replace example equipment, routes, labels, component balance, title and stream data, and recompute checks for the new topology. Never substitute ethanol data for a different process. Do not promise unsupported formats. Do not require a local server or unpacking by the user.

For a new design, translate the user's description to structured JSON before drawing. Use references/diagram.schema.json and the references/pumping.json, control.json, heat.json and recycle.json examples. Keep only the user's supplied values and explicitly identified assumptions. Unknowns stay null. Choose BFD for functional blocks, PFD for principal units, PID for conceptual piping and signal lines, UFD for utilities. Inspect scripts/symbols_embedded.py for the 117 symbol names and port names. Connect tag.port to tag.port. For example P-101.discharge goes to E-101.left. Provide absolute pressure in bar and flow in kg/h. Use matching loop IDs for signals.

Where Python is available, put scripts on sys.path, import Diagram and render from engine, and call render(Diagram.model_validate(model), output_directory, ['svg','pdf','png','vsdx','json','py']) using only requested formats. The adapter needs Pydantic 2, Pillow and ReportLab. For custom layouts or missing Pydantic, use scripts/pfd_lib.py directly as demonstrated by ethanol.py. That renderer can write SVG and VSDX with the standard library. Check generated files, warnings, collisions, crossings and mass residuals before returning results. Do not report a null residual as a pass. Inspect the preview if possible. Revisions must retain existing tags and history.

If the host cannot access files or run Python, state this clearly. Provide the structured design and editable SVG source in chat when feasible. Do not claim files were generated without execution. Always identify drawings as conceptual and requiring qualified engineering review.
