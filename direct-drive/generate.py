"""Light Table DD1. CadQuery 2.7.0. Run in a copy. Overwrites generated files."""
from pathlib import Path
import math
import cadquery as cq
from cadquery import exporters
ROOT=Path(__file__).resolve().parent
# All the dimensions are mm. Z=0 is the running surface underneath the arm.
L=220.0
MOTOR_PITCH=31.0
MOTOR_BOSS=22.65
HUB_RADIUS=6.35
SHAFT_PASS=5.8
SCREW_PASS=3.55
PUCK=15.0
MAG_POCKET=13.30
TIP_HALF=11.8
def wp(x=0,y=0,z=0):return cq.Workplane('XY',origin=(x,y,z))
def box(x,y,z,l,w,h,r=0):
    p=wp(x,y,z).rect(l,w).extrude(h)
    return p.edges('|Z').fillet(r) if r else p
def cyl(x,y,z,d,h):return wp(x,y,z).circle(d/2).extrude(h)
def bore(p,x,y,d=SCREW_PASS):return p.cut(cyl(x,y,-1,d,30))
def four(x,d):return [(x+i,j) for i in (-d,d) for j in (-d,d)]
def motor(p,x):
    p=bore(p,x,0,MOTOR_BOSS)
    for i,j in four(x,MOTOR_PITCH/2):p=bore(p,i,j)
    return p
def hub(p,x=0):
    p=bore(p,x,0,SHAFT_PASS)
    for i,j in [(HUB_RADIUS,0),(-HUB_RADIUS,0),(0,HUB_RADIUS),(0,-HUB_RADIUS)]:p=bore(p,x+i,j)
    return p
def base():
    p=motor(box(0,0,0,78,78,6,7),0)
    for i,j in four(0,31):p=bore(p,i,j,4.65)
    return p
def fit():
    # Test both interfaces separately, matching the 8 mm moving joints.
    p=box(0,0,0,47,47,8,5).union(box(28,0,0,39,29,8,5))
    return hub(motor(p,0),34)
def shoulder():
    p=box(L/2,0,0,L,30,8).union(cyl(0,0,0,30,8))
    p=p.union(box(L,0,0,48,48,8,5))
    for x in (58,L-58):
        for y in (-5.5,5.5):p=p.cut(box(x,y,-1,5.5,3,11,1))
    return motor(hub(p),L)
def tip_pad(h):
    return box(L,0,0,18,34,h,4.2)
def forearm():
    p=box((L-4)/2,0,0,L-4,24,8).union(cyl(0,0,0,28,8))
    p=p.union(box(L/2+7,0,8,L-24,18,4,3))
    p=p.union(tip_pad(12))
    for y in (-TIP_HALF,TIP_HALF):
        p=bore(p,L,y)
        # Hex trap opens on underside. 6.0 across flats and 6 deep.
        p=p.cut(wp(L,y,-1).polygon(6,6.0/math.cos(math.pi/6)).extrude(7))
    return hub(p)
def lid():
    # Z=0 mates to the link. Print with the solid face down.
    p=tip_pad(5).cut(box(L,0,-1,MAG_POCKET,MAG_POCKET,4.45))
    for y in (-TIP_HALF,TIP_HALF):
        p=bore(p,L,y)
        p=p.cut(cq.Solid.makeCone(1.65,3.55,1.90,(L,y,3.20),(0,0,1)))
    return p.translate((-L,0,0))
def puck():return cyl(0,0,0,25,PUCK).edges('>Z or <Z').chamfer(.6)
def parts():return dict(DD00_Fit=fit(),DD01_Base=base(),DD02_Shoulder=shoulder(),DD03_Forearm=forearm(),DD04_Lid=lid(),DD05_Glide=puck())
def pose(p,x,y,z,a=0):return p.rotate((0,0,0),(0,0,1),a).translate((x,y,z)) if a else p.translate((x,y,z))
def assembly(ps,ang=85):
    # Hang the motor bodies below their mounting plates. Hubs attach to links from below.
    out={}
    def add(n,p,x=0,y=0,z=0,a=0):out[n]=pose(p,x,y,z,a)
    add('Base',ps['DD01_Base'],z=36)
    add('Shoulder',ps['DD02_Shoulder'],z=51)
    add('Forearm',ps['DD03_Forearm'],L,0,66,ang)
    add('Lid',ps['DD04_Lid'].translate((L,0,0)),L,0,78,ang)
    add('Magnet',box(L,0,0,12.7,12.7,3.175),L,0,78,ang)
    add('Foot',ps['DD05_Glide'],L,0,1.5)
    add('Tape',cyl(L,0,16.5,23,.5))
    add('Slider',cyl(L,0,0,23,1.5))
    for k,(x,y) in enumerate(four(0,31)):
        add('Stand'+str(k),wp(x,y).circle(5).circle(2.25).extrude(36))
    for n,x,z in [('1',0,36),('2',L,51)]:
        add('M'+n,box(x,0,z-34,42.3,42.3,34,2.3))
        add('Pilot'+n,cyl(x,0,z,22,2).cut(cyl(x,0,z-1,5.01,4)))
        add('Shaft'+n,cyl(x,0,z,5,21)) # longest shaft
        add('Hub'+n,wp(x,0,z+10).circle(9.5).circle(2.505).extrude(5))
        for k,(i,j) in enumerate(four(x,MOTOR_PITCH/2)):
            add('MountHead'+n+str(k),cyl(i,j,z+(6 if n=='1' else 8),6.0,3.5))
        for k,(i,j) in enumerate([(HUB_RADIUS,0),(-HUB_RADIUS,0),(0,HUB_RADIUS),(0,-HUB_RADIUS)]):
            add('HubHead'+n+str(k),cyl(i,j,0,6,3.5),x,0,z+23,0 if n=='1' else ang)
    for k,(x,y) in enumerate(four(0,31)):add('StandHead'+str(k),cyl(x,y,42,9.5,4))
    return out
def plate(p,key):
    if key[:4] in ('DD02','DD03'):p=pose(p,0,0,0,45)
    if key.startswith('DD04'):p=p.rotate((0,0,0),(1,0,0),180)
    b=p.val().BoundingBox()
    return p.translate((-b.xmin,-b.ymin,-b.zmin))
def save(ps):
    for key,p in ps.items():
        assert len(p.solids().vals())==1 and p.val().isValid(),key
        exporters.export(p,str(ROOT/(key+'.step')))
        m=plate(p,key)
        b=m.val().BoundingBox()
        m.val().exportStl(str(ROOT/(key+'.stl')),tolerance=.015,angularTolerance=.075,relative=False)
        print(key,'bed bounds',*(round(v,3) for v in (b.xlen,b.ylen,b.zlen)),'volume cm3',round(m.val().Volume()/1000,2))
    a=cq.Assembly(name='Direct_drive_DD1')
    cols={'Base':(.08,.20,.29),'Shoulder':(.01,.52,.48),'Forearm':(.95,.39,.09),'Lid':(.09,.22,.3),'Foot':(.1,.25,.32),'M1':(.17,.20,.22),'M2':(.17,.20,.22)}
    for n,p in assembly(ps,-85).items():
        a.add(p.val(),name=n,color=cq.Color(*cols.get(n,(.65,.69,.72))))
    a.save(str(ROOT/'DD1_Assembly_VIEW_ONLY.step'))
if __name__=='__main__':save(parts())
