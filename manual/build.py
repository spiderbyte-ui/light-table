"""Hand-operated 1:1 two-link demonstrator. CadQuery 2.7.0, dimensions in mm."""
import cadquery as cq
from pathlib import Path
ROOT = Path(__file__).resolve().parent
L = 220.0
D = 4.5  # M4 pivot clearance
T = 6.0
def disk(d,h,x=0,y=0,z=0):
    return cq.Workplane("XY",origin=(x,y,z)).circle(d/2).extrude(h)
def bore(part,x,y=0):
    return part.cut(disk(D,25,x,y,-1))
def link():
    bar=cq.Workplane('XY').center(L/2,0).slot2D(L+20,20).extrude(T)
    return bore(bore(bar,0),L)
def base():
    plate=cq.Workplane("XY").rect(76,56).extrude(6).edges('|Z').fillet(7)
    for x in [-29,29]:
        for y in [-19,19]:
            plate=bore(plate,x,y)
    # 90 degree countersink opens on the underside for a flush M4 x 20.
    return bore(plate,0).cut(cq.Solid.makeCone(4.7,2.15,2.55,(0,0,0),(0,0,1)))
def spacer():
    return bore(disk(13,10),0)
def write(name,part,diagonal=False):
    assert len(part.solids().vals())==1 and part.val().isValid()
    cq.exporters.export(part,str(ROOT/'cad'/(name+'.step')))
    if diagonal: part=part.rotate((0,0,0),(0,0,1),45)
    bb=part.val().BoundingBox()
    part=part.translate((-bb.xmin,-bb.ymin,-bb.zmin))
    part.val().exportStl(str(ROOT/'print'/(name+'.stl')),tolerance=.012,angularTolerance=.07,relative=False)
    print(name,*(round(v,2) for v in [bb.xlen,bb.ylen,bb.zlen]))
if __name__=='__main__':
    for folder in ['cad','print']:(ROOT/folder).mkdir(exist_ok=True)
    write('A_PivotBase',base())
    write('B_Link_print_two',link(),True)
    write('C_ElbowSpacer',spacer())
