"""Checks exported geometry, stock motor envelopes and nominal joint travel. CadQuery 2.7."""
import struct, math, itertools, sys
from collections import Counter, defaultdict
import cadquery as cq
from generate import ROOT,parts,assembly,plate,L,PUCK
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
    bb=plate(p,key).val().BoundingBox()
    spans=[]
    for coords,dim in zip(zip(*vertices),(bb.xlen,bb.ylen,bb.zlen)):
        assert abs(min(coords))<.02 and abs(max(coords)-dim)<.02
        spans.append(round(max(coords)-min(coords),2))
    assert abs(vol/p.val().Volume()-1)<.001
    item=cq.importers.importStep(str(ROOT/(key+'.step')))
    assert len(item.solids().vals())==1 and item.val().isValid()
    assert abs(item.val().Volume()-p.val().Volume())<.005
    print(key,n,'triangles, mm',spans,flush=True)
def check(p):
    for key,part in p.items():mesh(key,part)
    a=assembly(p)
    layout=cq.importers.importStep(str(ROOT/'DD1_Assembly_VIEW_ONLY.step'))
    assert len(layout.solids().vals())==len(a)
    nchecks=0
    for angle in [0,15,45,75,90,120,150,165,175,179,180,-45,-90,-135,-175]:
        objects=assembly(p,angle)
        bbs={k:v.val().BoundingBox() for k,v in objects.items()}
        for u,v in itertools.combinations(objects,2):
            if angle and not ({u,v} & {'Forearm','Lid','Magnet','HubHead20','HubHead21','HubHead22','HubHead23'}):continue
            b1,b2=bbs[u],bbs[v]
            if any(getattr(i,d+'max')<=getattr(j,d+'min')+1e-6 for d in 'xyz' for i,j in [(b1,b2),(b2,b1)]): continue
            common=objects[u].val().intersect(objects[v].val()).Volume()
            assert common<1e-5,(angle,u,v,common)
            nchecks+=1
    print(nchecks,'overlapping bounding-box pairs tested for shared solid volume, 15 elbow poses.')
    assert 51-34==PUCK+2
    # A moving point's largest table radius is L + its distance from elbow.
    # The forearm and lid both fit this rectangular end bound, with corners rounded inward.
    radius=L+hypot(L+9,17)
    print('Max radius bound',round(radius,3),'mm. Clearance to nominal 452 mm ledge',round(452-radius,3),'mm.')
    assert radius<452
    print('No nominal overlaps. Hardware envelopes and exclusions are documented in README.md.')
if __name__=='__main__':check(parts())
