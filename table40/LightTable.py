"""Light Table 40 • parametric bench parts • revision 1 • millimetres.
Python 3.11+ with cadquery==2.7.0. Run: python LightTable.py
Change BELT_MM or TRIM to regenerate both links together. TRIM affects
preload: start at zero. For other pulleys, change the design, not just C.
Rebuilds printed parts, native solids, nominal cut outlines and layout in
the directory alongside this script. Static guides describe defaults only.
New geometry for Matt G's / Rob Dobson's SandBot. See README for sources.
"""
from pathlib import Path
import math
import cadquery as cq
from cadquery import exporters as ex
from math import cos, sin, pi, radians, sqrt
HERE=Path(__file__).resolve().parent
BELT_MM=560.0                # pitch length, closed, 2 mm GT2, two 60T sprockets
TRIM=0.0                     # empirical centre-distance correction, mm
C=(BELT_MM-2*60)/2+TRIM
SHAFT=14.80                  # bearing journals, diameter
SEAT=21.30                   # printed bearing hole, diameter
FLATS=7.70                   # two-flat elbow shaft, dimension across flats
M3=3.30                      # FDM clearance diameter
MAG=13.10                    # square pocket, 12.70 nominal magnet
N=16                         # LED liner segments
WALL=460                     # inner radius at LED substrate
MOTOR=34.0                   # measure the body incl. end caps, no boss
GAP=40.0                     # keep fixed unless redesigning stack
assert BELT_MM%2==0 and C>110
assert 2*C+13<WALL, 'Check magnet, ball and wall clearance'
assert GAP-MOTOR>3
def wp(z=0,x=0,y=0):return cq.Workplane("XY",origin=(x,y,z))
def disk(d,z,h,x=0,y=0):return wp(z,x,y).circle(d/2).extrude(h)
def box(w,d,z,h,x=0,y=0):return wp(z,x,y).rect(w,d).extrude(h)
def annulus(od,id,z,h):return wp(z).circle(od/2).circle(id/2).extrude(h)
def countersink(x,y,z,up=True):
    # 90 degree, opening diameter 6.6. The offset ensures a clean boolean.
    return cq.Solid.makeCone(3.40,1.60,1.80,(x,y,z+(.1 if up else -.1)),(0,0,-1 if up else 1))
def cross_hole(z,d):
    return cq.Workplane('YZ',origin=(-12,0,z)).circle(d/2).extrude(24)
def spline(z,h):
    # 12 points on 14.8 diameter with valleys at radius 5.9787
    p=[(r*cos(i*pi/12),r*sin(i*pi/12)) for i in range(24)
       for r in [7.40 if i%2==0 else 5.9787]]
    return wp(z).polyline(p).close().extrude(h)
def twoflat(z,h):
    return disk(SHAFT,z,h).intersect(box(FLATS,18,z-1,h+2))
def upper():
    # Broad face on build plate. Shoulder at x=0, elbow at x=C.
    s=box(C,24,0,7,C/2).union(disk(30,0,7)).union(disk(30,0,7,C))
    # Blend into the bearing bosses in plan.
    s=s.edges('|Z').fillet(3.0)
    s=s.union(disk(23.516,7,.50)).union(disk(17.372,7.50,1.242))
    s=s.union(disk(SHAFT,8.742,67.910)).union(spline(76.652,16.350))
    s=s.cut(cross_hole(90.936,2.20))
    s=s.cut(disk(18,-1,10,C)).cut(disk(SEAT,-1,5.10,C))
    for y in [-7,7]:
        s=s.cut(disk(2,-1,10,29.887,y))
        for dx in [36.449,26.449]:
            s=s.cut(disk(M3,-1,10,C-dx,y)).cut(countersink(C-dx,y,0,False))
    return s
def lower():
    # Elbow at x=0, magnet at x=C. 4 mm beam, 3 mm on source.
    s=box(C,16,0,4,C/2).union(disk(24,0,4)).union(disk(16,0,8,C))
    s=s.union(disk(17.372,4,5.90)).union(disk(SHAFT,9.9,7.548))
    s=s.union(twoflat(17.448,23.544)).cut(cross_hole(38.334,2.30))
    return s.cut(disk(M3,-1,11,C)).cut(wp(4.50,C).polygon(6,7.0).extrude(5))
def gauge():
    # Single test print. Seat depth and through relief are the same as the link.
    s=box(64,28,0,6,2).edges('|Z').fillet(4)
    s=s.cut(disk(18,-1,9,2)).cut(disk(SEAT,-1,5.10,2))
    s=s.union(disk(SHAFT,6,6,-17)).union(spline(12,8).translate((-17,0,0)))
    s=s.union(disk(SHAFT,6,6,21)).union(twoflat(12,8).translate((21,0,0)))
    return s.cut(disk(M3,-1,10,-25,9))
def cup():
    # M3x10 countersunk fastener inserted BEFORE magnet. Bond magnet.
    s=box(18,18,0,5.4).edges('|Z').fillet(2)
    return s.cut(box(MAG,MAG,2.4,4)).cut(disk(M3,-1,8)).cut(countersink(0,0,2.4))
def liner():
    # 0.40 mm joint at mean radius. Glue to bare deck outside fabric.
    ri,ro=WALL,WALL+12
    a=pi/N-0.20/(WALL+6)
    def pt(r,t):return (r*sin(t),r*cos(t))
    s=(wp().moveTo(*pt(ri,-a)).threePointArc(pt(ri,0),pt(ri,a))
       .lineTo(*pt(ro,a)).threePointArc(pt(ro,0),pt(ro,-a)).close().extrude(26))
    return s.translate((0,-ri*cos(a),0))
def frame(top):
    # New mounting pattern. Retains the 36.8 mm nominal motor centres
    # and source stabilizer holes. One output faces up, the other down.
    side=1 if top else -1
    s=box(156,76,0,5).edges('|Z').fillet(7)
    s=s.cut(disk(SEAT,-1,7))
    s=s.cut(wp(-1,36.8*side).slot2D(26,21).extrude(7))
    s=s.cut(wp(-1,52*side).slot2D(26,6).extrude(7))
    for d in [-1,1]:
        for y in [-15.5,15.5]:
            for x in [21.3,52.3]:
                s=s.cut(wp(-1,x*d,y).slot2D(4+M3,M3).extrude(7))
        for x,y in [(8,22.468),(11.249,-22.374)]:
            s=s.cut(disk(M3,-1,7,d*x,y))
        for y in [-33.5,33.5]:
            for x in [10,20,30,40,50,60]:
                s=s.cut(disk(M3,-1,7,d*x,y))
            s=s.cut(disk(4.5,-1,7,d*70,y))
        for y in [7.5,-7.5]:
            s=s.cut(disk(M3,-1,7,d*70,y))
        s=s.cut(disk(M3,-1,7,0,d*33.5))
    return s
def retainer():
    s=box(24,53,0,5).edges('|Z').fillet(3)
    for d in [-1,1]:
        s=s.union(disk(8,0,5,d*11.249,-22.374))
        for x,y in [(8,22.468),(11.249,-22.374)]:
            s=s.cut(disk(M3,-1,7,d*x,y))
    return s.cut(disk(17,-1,7))
def motor_pad():
    # Use a matching 40 mm stack even if body length varies.
    t=GAP-MOTOR
    s=box(40.3,40.3,0,t).edges('|Z').chamfer(3).cut(disk(24,-1,t+2))
    for x in [-15.5,15.5]:
        for y in [-15.5,15.5]:s=s.cut(disk(M3,-1,t+2,x,y))
    return s
def parts():
    return {'01_FitCheck':gauge(),'02_UpperArm':upper(),'03_LowerArm':lower(),
            '04_MagnetCup':cup(),'05_LEDWall':liner(),'06_BasePlate':frame(False),
            '07_TopPlate':frame(True),'08_BearingRetainer':retainer(),
            '09_MotorPad':motor_pad(),'10_PlateSpacer':annulus(7.5,3.5,0,GAP),
            '11_ShaftShim':annulus(17.3,15.2,0,2.8)}
def layout(p,folder):
    # Spatial reference only. Sketches plate heights, floor and ball.
    # No gears, belts, drive hardware, LED tape, supports below or leg structure.
    a=cq.Assembly(name="Light_Table_40")
    def add(part,name,rgb):
        a.add(part.val(),name=name,color=cq.Color(*rgb))
    wood=(0.58,0.34,0.18);ink=(.13,.23,.28);accent=(.05,.55,.55)
    add(annulus(1016,960,111,36.7625),'Rim_40in',wood)
    add(annulus(1016,904,93,18),'Support_ledge',wood)
    add(disk(950,111,4.7625),'Sand_floor',(.75,.87,.9,.22))
    add(disk(1016,147.7625,6.35),'Cover_envelope_only',(.75,.87,.9,.12))
    add(annulus(944,920,115.7625,26),'LED_wall_envelope',(.92,.8,.55,.55))
    add(p['06_BasePlate'].translate((0,0,18.23)),'Base',ink)
    add(p['07_TopPlate'].translate((0,0,63.23)),'Top',ink)
    def flip(s,z,x=0):return s.rotate((0,0,0),(1,0,0),180).translate((x,0,z))
    add(flip(p['02_UpperArm'],95),'Shoulder_to_elbow',accent)
    add(flip(p['03_LowerArm'],104.9,C),'Elbow_to_ball',(.84,.38,.10))
    add(p['04_MagnetCup'].translate((2*C,0,104.9)),'Cup',ink)
    add(box(12.7,12.7,107.3,3.175,2*C),'Magnet',(.5,.5,.5))
    add(wp(115.7625+1+7.9375,2*C).sphere(7.9375),'Ball',(.57,.65,.7))
    a.save(str(folder/'Layout_DO_NOT_PRINT.step'))
def export_cut(part,path):
    import ezdxf
    ex.export(part.section(2.5),str(path))
    d=ezdxf.readfile(path)
    for entity in d.modelspace():entity.translate(0,0,-2.5)
    d.saveas(path)
def main():
    st=HERE/'Print';ca=HERE/'CAD';cu=HERE/'Cut'
    for d in [st,ca,cu]:d.mkdir(exist_ok=True)
    p=parts()
    for name,part in p.items():
        assert len(part.solids().vals())==1 and part.val().isValid(),name
        ex.export(part,str(ca/(name+'.step')))
        if 'Arm' in name:
            part=part.rotate((0,0,0),(0,0,1),45)
        b=part.val().BoundingBox()
        print(name, 'mm',*[round(v,2) for v in [b.xlen,b.ylen,b.zlen]], 'cm3', round(part.val().Volume()/1000,2))
        part=part.translate((-b.xmin,-b.ymin,-b.zmin))
        part.val().exportStl(str(st/(name+'.stl')),tolerance=0.012,angularTolerance=0.065,relative=False)
        if name.startswith(('06','07','08')):
            # Actual contours at mid-height. No kerf offset, no countersinks.
            export_cut(p[name],cu/(name+'_5mm.dxf'))
    layout(p,ca)
if __name__=='__main__':main()
