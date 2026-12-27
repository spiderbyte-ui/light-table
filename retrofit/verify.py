"""Checks exported geometry, stock motor envelopes and nominal joint travel. CadQuery 2.7."""
import struct, math, itertools, sys
from collections import Counter, defaultdict
import cadquery as cq
from envelope import *
ROOT=R
from math import sin,cos,radians,hypot
def mesh(key,p):
    f=ROOT/(key+'.stl')
    buf=f.read_bytes()
    n=struct.unpack_from('<I',buf,80)[0]
    assert len(buf)==84+50*n
    edges=Counter()
    vertices=set()
    adj=defaultdict(set)
    vol=0
    for rec in struct.iter_unpack('<12fH',buf[84:]):
        a,b,c=rec[3:6],rec[6:9],rec[9:12]
        assert len({a,b,c})==3
        for u,v in ((a,b),(b,c),(c,a)):
            edges[(u,v)]+=1
            adj[u].add(v)
        vertices.update([a,b,c])
        cross=(b[1]*c[2]-b[2]*c[1],b[2]*c[0]-b[0]*c[2],b[0]*c[1]-b[1]*c[0])
        vol+=sum(u*v for u,v in zip(a,cross))/6
        assert (cq.Vector(b)-cq.Vector(a)).cross(cq.Vector(c)-cq.Vector(a)).Length>1e-10
    assert all(n==1 and edges[(b,a)]==1 for (a,b),n in edges.items()),key
    todo=[next(iter(vertices))]
    left=vertices.copy()
    while todo:
        v=todo.pop()
        if v in left:
            left.remove(v)
            todo.extend(adj[v] & left)
    assert not left
    bb=orient(key,p).val().BoundingBox()
    spans=[]
    for coords,dim in zip(zip(*vertices),(bb.xlen,bb.ylen,bb.zlen)):
        assert abs(min(coords))<.02 and abs(max(coords)-dim)<.02
        spans.append(round(max(coords)-min(coords),2))
    assert abs(vol/p.val().Volume()-1)<.001
    item=cq.importers.importStep(str(ROOT/(key+'.step')))
    assert len(item.solids().vals())==1 and item.val().isValid()
    assert abs(item.val().Volume()-p.val().Volume())<.005
    print(key,n,'triangles, mm',spans,flush=True)
def packed(name,ct):
    raw=(ROOT/(name+'.stl')).read_bytes()
    assert len(raw)==84+50*struct.unpack_from('<I',raw,80)[0]
    adj=defaultdict(set)
    edges=Counter()
    for rec in struct.iter_unpack('<12fH',raw[84:]):
        a,b,c=rec[3:6],rec[6:9],rec[9:12]
        for u,v in ((a,b),(b,c),(c,a)):
            edges[(u,v)]+=1
            adj[u].add(v)
    assert all(n==1 and edges[(b,a)]==1 for (a,b),n in edges.items())
    left=set(adj)
    boxes=[]
    while left:
        todo=[next(iter(left))]
        group=set()
        while todo:
            v=todo.pop()
            if v in left:
                left.remove(v)
                group.add(v)
                todo.extend(adj[v] & left)
        boxes.append([(min(v),max(v)) for v in zip(*group)])
    assert len(boxes)==ct
    assert all(abs(b[2][0])<.001 for b in boxes)
    for a,b in itertools.combinations(boxes,2):
        assert any(max(x[0]-y[1],y[0]-x[1])>4 for x,y in zip(a,b))
    print(name,ct,'separate shells',*(round(max(v),2) for v in zip(*adj)))
def overlap(a,b):
    b1,b2=a.val().BoundingBox(),b.val().BoundingBox()
    if any(getattr(i,d+'max')<=getattr(j,d+'min')+1e-6 for d in 'xyz' for i,j in [(b1,b2),(b2,b1)]):return False
    return a.val().intersect(b.val()).Volume()>1e-5
def fit(ps,old):
    # Separate rigid dovetails from the compliant catches for an insertion test.
    saddle=ps['T1_Shoe']
    cap=ps['T3_Slide']
    track=saddle.cut(rect(-32,10,-16,16,11,12))
    arm=move(old[1],x=-L)
    block=ps['T2_Plug']
    sample=rect(-6.35,6.35,-6.35,6.35,17.9,3.175)
    assert not any(overlap(saddle,p) for p in (arm,block,cap,sample))
    for i in range(42):
        for item in (block,cap,sample):
            v=move(item,x=i)
            assert not overlap(track,v)
            assert not overlap(arm,v)
    # Rigid hooks intersect towers during travel but clear when seated.
    assert overlap(saddle,move(cap,x=4))
    assert overlap(saddle,move(cap,x=-.55))
    # A planar approximation of both mirror-image flexible tongues.
    # Estimate travel if each tongue is squeezed 1.85 mm at x=-29.
    # For small displacements use the shape of a tip-loaded cantilever.
    def motion(x):
        q=(4-x)/33.0
        return 1.85*q*q*(3-q)*.5
    for i in range(371):
        x=-30+i*.1
        if x>3:break
        # Outermost points of the locking ramp, including its shoulder.
        y=12.2+1.45*max(0,min(1,(x+26.7)/4.5)) if x<=-21 else 12.2
        if x<=-16.6:assert y-motion(x)<12.55
        assert 10.4-motion(x)>8.1
    # Pocket walls and roof and remaining headroom with the block in place.
    assert 8.1-MAG/2>=1.2 and 21.4-6.3-11.6-3.175>.2
    print('Checked insertion, stop and latch travel estimate. Physical snap test required.',flush=True)

def check():
    ps=parts()
    for k,p in ps.items():mesh(k,p)
    packed('01_SnapHolder',3)
    packed('02_MotorAdapters',6)
    old=original()
    fit(ps,old)
    for drive,label in ((False,'Hand'),(True,'Motors')):
        g=scene(ps,old,drive)
        print(label,flush=True)
        for angle in [0,30,60,75,90,120,150,165,175,178,180,-45,-90,-135,-165,-178]:
            d=place(g,angle)
            for k,j in itertools.combinations(d,2):
                if angle!=0 and ((k in g[2])==(j in g[2])):continue
                assert not overlap(d[k],d[j]),(k,j,angle)
        # The fixed post heads reach 52, while the rotating fastener bottoms are at 54.5.
        if drive:
            for turn in range(0,360,15):
                d=place(g,180,turn)
                for k,j in itertools.product(g[0],g[1]):
                    if k in ('Motor0','Bridge','Boss0') and j=='Shaft0':continue
                    assert not overlap(d[k],d[j]),(k,j,turn)
        m=cq.importers.importStep(str(R/(label+'_VIEW_ONLY.step')))
        assert len(m.solids().vals())==len(d)
        print('Passed all 16 elbow poses, valid STEP assembly.',flush=True)
if __name__=='__main__':check()
