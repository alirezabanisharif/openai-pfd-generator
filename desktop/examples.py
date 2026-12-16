"""Generate illustrative, editable regression cases."""
from engine import *
def case(title,units,pairs,kind='PFD'):
    equipment=[]
    for item in units.split():
        tag,sym,*xy=item.split(':')
        equipment.append(Equipment(tag=tag,symbol=sym,boundary={'IN':'feed','OUT':'product'}.get(tag),
            x=int(xy[0]) if xy else None,y=int(xy[1]) if xy else None,dcs=tag.startswith('FIC')))
    streams=[]
    for i,edge in enumerate(pairs.split(),1):
        a,b=edge.split('>')
        sig='FT-' in edge or 'FIC-' in edge
        streams.append(Stream(id=str(i),source=a,target=b,kind='signal' if sig else 'utility' if kind=='UFD' else 'process',
            loop='101' if sig else None,kg_h=100 if title=='Transfer line' else None))
    return Diagram(kind=kind,project=Project(title=title,drawing_number=kind+'-001'),equipment=equipment,streams=streams,
                   assumptions=['Illustrative steady flow of 100 kg/h'] if title=='Transfer line' else [])

cases={
'pumping':case('Transfer line','IN:tank_open P-101:pump_centrifugal E-101:hx_generic OUT:tank_open',
    'IN.right>P-101.suction P-101.discharge>E-101.left E-101.right>OUT.left'),
'heat':case('Utility heat recovery','IN:block E-1:hx_generic E-2:hx_generic OUT:block',
    'IN.right>E-1.left E-1.right>E-2.left E-2.right>OUT.left','UFD'),
'scrubbing':case('Packed bed gas wash','Gas:block:155:320 T-1:scrubber_packed:750:320 CleanGas:block:750:110 Wash:block:1320:294 Drain:block:750:530','Gas.right>T-1.gas_in T-1.gas_out>CleanGas.bottom Wash.left>T-1.liquid_in T-1.bottom>Drain.top'),
'stripping':case('Air stripping','Air:block:180:420 T-2:column_packed:750:300 Vent:block:750:110 Water:block:1320:180 Treated:block:750:530','Air.right>T-2.left T-2.top>Vent.bottom Water.right>T-2.right T-2.bottom>Treated.top'),
'control':case('Flow control loop','IN:block:160:420 FT-101:instrument:540:420 FV-101:valve_control:950:420 OUT:block:1330:420 FIC-101:instrument:950:160',
    'IN.right>FT-101.left FT-101.right>FV-101.inlet FV-101.outlet>OUT.left FT-101.top>FIC-101.left FIC-101.bottom>FV-101.actuator','PID'),
'recycle':case('Recycle and separation','IN:block Mix:block Separate:block OUT:block',
    'IN.right>Mix.left Mix.right>Separate.left Separate.right>OUT.left Separate.bottom>Mix.bottom','BFD')
}
if __name__=='__main__':
    for name,d in cases.items():
        dest=ROOT/'samples'/name
        result=render(d,dest,['pdf','png','vsdx','py','json','svg'])
        print(name,result['warnings'],result['crossings'])


