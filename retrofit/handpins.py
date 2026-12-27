"""Optional PETG quick pins for a hand-operated, unloaded mock-up only."""
from build import *
from verify import mesh, packed, overlap
def pin(z,flat):
    if flat:
        head=w().add(cq.Solid.makeCone(4.4,2,2.4))
    else:
        head=disk(0,0,0,8,2)
    stem=disk(0,0,2,4,z-2)
    waist=disk(0,0,z,3,2)
    lip=disk(0,0,z+2,4,1.6).edges('>Z').chamfer(.25)
    return head.union(stem).union(waist).union(lip)
def fork():
    p=rect(-8.5,3.6,-3.25,3.25,0,1.6,.65)
    gap=[(-5,1.7),(.35,1.7),(1.35,1.25),(1.75,1.25),(3.6,2.1),(5,2.1)]
    hole=w(0,0,-1).polyline(gap+[(x,-y) for x,y in reversed(gap)]).close().extrude(4)
    return p.cut(hole).edges(cq.selectors.NearestToPointSelector((-5,1.7,.8))).fillet(.7).edges(cq.selectors.NearestToPointSelector((-5,-1.7,.8))).fillet(.7)
def make():
    ps={'H1_Center':pin(13.8,True),'H2_Elbow':pin(27.4,False),'H3_Fork':fork(),'H4_Washer':w().circle(5).circle(2.35).extrude(.8)}
    for k,p in ps.items():
        assert len(p.solids().vals())==1 and p.val().isValid()
        cq.exporters.export(p,str(R/(k+'.step')))
        stl(orient(k,p),R/(k+'.stl'))
        mesh(k,p)
    name='03_HandPins'
    combine(name,[('H1_Center',1,0),('H2_Elbow',17,0),('H3_Fork',33,0),('H3_Fork',51,0)]+[('H4_Washer',x,y) for x in (0,16,32) for y in (15,31)])
    packed(name,10)
    from envelope import original
    base,link,spacer=original()
    for k,z in [('H1_Center',13.8),('H2_Elbow',27.4)]:
        shaft=ps[k]
        clip=move(ps['H3_Fork'],z=z+.2)
        assert not overlap(shaft,clip)
        assert overlap(shaft,move(clip,x=-1.55))
        if k=='H1_Center':
            stack=[base,move(link,z=6.8)]
            rings=[6,12.8]
        else:
            stack=[move(link,z=2.8),move(spacer,z=9.6),move(link,z=20.4)]
            rings=[2,8.8,19.6,26.4]
        for item in stack+[move(ps['H4_Washer'],z=h) for h in rings]:
            assert not overlap(shaft,item) and not overlap(clip,item)
    print('Nominal hand stacks clear. Test the retention force on a real print.')
if __name__=='__main__':make()
