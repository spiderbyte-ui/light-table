"""Manual to twin motor conversion R1. Units mm. Python 3.12 + CadQuery 2.7.0.
Run in a spare copy. STLs and STEP exports are regenerated in this folder.
"""
import math,struct
from pathlib import Path
import cadquery as cq
R=Path(__file__).resolve().parent
# Original parts: 20 x 6 mm capsule, 220 mm between holes. Adjust only after measuring.
L=220
OFFSET=38
WIDTH=20.5                   # cheek separation
PIN=4.05
MAG=13.4
M3=3.55
M4=4.6
BOSS=22.65
GLIDE=25.0
def w(x=0,y=0,z=0):return cq.Workplane('XY',origin=(x,y,z))
def rect(a,b,c,d,z,t,r=0):
    p=w((a+b)/2,(c+d)/2,z).rect(b-a,d-c).extrude(t)
    return p.edges('|Z').fillet(r) if r else p
def disk(x,y,z,d,t):return w(x,y,z).circle(d/2).extrude(t)
def cut(p,x,y,d=M3):return p.cut(disk(x,y,-2,d,35))
def nut(p,x,y,depth):
    return p.cut(w(x,y,-1).polygon(6,6.1/math.cos(math.pi/6)).extrude(depth+1))
def flush(p,x,y,top):
    return cut(p,x,y).cut(cq.Solid.makeCone(1.65,3.55,1.9,(x,y,top-1.8),(0,0,1)))
def move(p,x=0,y=0,z=0,a=0):
    return p.rotate((0,0,0),(0,0,1),a).translate((x,y,z)) if a else p.translate((x,y,z))
def motor(p):
    p=cut(p,0,0,BOSS)
    for x in (-15.5,15.5):
        for y in (-15.5,15.5):p=cut(p,x,y)
    return p
holes=((0,6.35),(0,-6.35),(6.35,0),(-6.35,0))
def hub(p,recess=False):
    p=cut(p,0,0,5.8)
    for x,y in holes:
        p=cut(p,x,y)
        if recess:p=p.cut(disk(x,y,4.8,6.25,5))
    return p
def section(x1,x2,pts):
    return cq.Workplane('YZ',origin=(x1,0,0)).polyline(pts).close().extrude(x2-x1)
def strap():
    # Origin at the arm's last hole, on the underside of the arm.
    p=rect(-30,9,-14.5,14.5,-2.6,2.6,2.5).union(disk(0,0,0,PIN,4))
    for sign in (-1,1):
        section_yz=[(10.35,-1),(14.5,-1),(14.5,11),(8.45,11),(8.45,9.5),(10.35,7.6)]
        rail=section(-29,6,[(sign*y,z) for y,z in section_yz])
        p=p.union(rail)
        # Each short tower catches a spring above the track.
        p=p.union(rect(-20.6,-16.6,sign*12.55,sign*14.5,10,10))
    return p
def plug():
    return rect(-6.4,6.4,-6.4,6.4,6.3,11.6).edges('>Z or <Z').chamfer(.25)
def slide():
    # Print top down. The wide edge of the moving dovetail grows at 45 degrees.
    p=section(-27,9,[(-10,6.3),(10,6.3),(10,7.3),(8.1,9.2),(8.1,23),(-8.1,23),(-8.1,9.2),(-10,7.3)])
    # A wide nose bears against the ends of both rails at full insertion.
    p=p.union(rect(6.4,9,-10,10,6.3,16.7))
    p=p.union(rect(4,9,-12.2,12.2,11.4,11.6,1))
    for sign in (-1,1):
        edge=[(-30,10.4),(6,10.4),(6,12.2),(-21,12.2),(-21,13.65),(-22.2,13.65),(-26.7,12.2),(-30,12.2)]
        p=p.union(w(0,0,11.4).polyline([(x,y*sign) for x,y in edge]).close().extrude(11.6))
    # Root fillets spread strain in the plane of the layers.
    for sign in (-1,1):
        p=p.edges(cq.selectors.NearestToPointSelector((4,sign*10.4,17.2))).fillet(1.0)
    return p.cut(rect(-MAG/2,MAG/2,-MAG/2,MAG/2,5,16.4))
def bridge():
    p=motor(rect(-38,38,-28,28,0,6,5))
    for x in (-29,29):
        for y in (-19,19):p=cut(p,x,y,M4)
    return p
def crank():
    p=rect(-15,36,-15,53,0,10,6)
    p=p.cut(rect(-11,38,OFFSET-WIDTH/2,OFFSET+WIDTH/2,-1,7))
    return hub(cut(p,0,OFFSET,M4))
def elbow():
    p=rect(-36,24,-24,53,4,6,5)
    p=p.union(rect(-36,24,22.8,53,0,6,4))
    p=p.cut(rect(-38,11,OFFSET-WIDTH/2,OFFSET+WIDTH/2,-1,7))
    return motor(cut(p,0,OFFSET,M4))
def driver():
    p=rect(-14,32,-20,20,0,13.55,4)
    p=p.cut(rect(-11,34,-WIDTH/2,WIDTH/2,8,8))
    for y in (-15,15):p=nut(cut(p,6,y),6,y,5.8)
    return hub(p,True)
def keeper():
    p=rect(-11,31,-20,20,0,3,4)
    for y in (-15,15):p=flush(p,6,y,3)
    return p.union(disk(0,0,-4,PIN,4))
def puck():return disk(0,0,0,25,GLIDE).edges('>Z or <Z').chamfer(.6)
def parts():
    return {'T1_Shoe':strap(),'T2_Plug':plug(),'T3_Slide':slide(),'P1_Bridge':bridge(),
            'P2_Crank':crank(),'P3_Elbow':elbow(),'P4_Driver':driver(),'P5_Keeper':keeper(),'P6_Glide':puck()}
def orient(k,p):
    if k[:2] in ('T3','P2','P3','P5'):p=p.rotate((0,0,0),(1,0,0),180)
    b=p.val().BoundingBox()
    return p.translate((-b.xmin,-b.ymin,-b.zmin))
def stl(p,path):
    p.val().exportStl(str(path),tolerance=.01,angularTolerance=.075,relative=False)
def combine(name,layout):
    # Combine separate watertight shells without joining them.
    buf=bytearray()
    for key,x,y in layout:
        content=(R/(key+'.stl')).read_bytes()
        for row in struct.iter_unpack('<12fH',content[84:]):
            data=list(row)
            for i in (3,6,9):data[i]+=x;data[i+1]+=y
            buf.extend(struct.pack('<12fH',*data))
    (R/(name+'.stl')).write_bytes(name.encode().ljust(80)+struct.pack('<I',len(buf)//50)+buf)
def export(ps):
    for k,p in ps.items():
        assert len(p.solids().vals())==1 and p.val().isValid(),k
        cq.exporters.export(p,str(R/(k+'.step')))
        m=orient(k,p)
        b=m.val().BoundingBox()
        stl(m,R/(k+'.stl'))
        print(k,*(round(a,2) for a in [b.xlen,b.ylen,b.zlen]))
    combine('01_SnapHolder',[('T1_Shoe',0,0),('T3_Slide',0,35),('T2_Plug',45,0)])
    combine('02_MotorAdapters',[(k,x,y) for k,(x,y) in zip(list(ps)[3:],[(0,0),(82,0),(0,83),(66,83),(118,83),(66,129)],strict=True)])
if __name__=='__main__':export(parts())
