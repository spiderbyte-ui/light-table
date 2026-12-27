"""Arrange the four separate parts as one print. Run after build.py using Python 3.10+."""
from pathlib import Path
import struct
from collections import Counter
from math import sqrt
root=Path(__file__).resolve().parent
record=struct.Struct('<12fH')
placements=[('A_PivotBase.stl',6,132),('B_Link_print_two.stl',0,19),('B_Link_print_two.stl',19,0),('C_ElbowSpacer.stl',151,29)]
parts=[]
def check(tris):
    edges=Counter()
    for a,b,c in tris:
        assert len({a,b,c})==3
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n==1 and edges[(b,a)]==1 for (a,b),n in edges.items())
def readtris(data):
    return [(r[3:6],r[6:9],r[9:12]) for r in record.iter_unpack(data)]
for name,dx,dy in placements:
    raw=(root/'print'/name).read_bytes()
    assert len(raw)==84+50*struct.unpack_from('<I',raw,80)[0]
    data=bytearray()
    for r in record.iter_unpack(raw[84:]):
        q=list(r)
        for i in (3,6,9):
            q[i]+=dx
            q[i+1]+=dy
        data.extend(record.pack(*q))
    tris=readtris(data)
    check(tris)
    vs={v for t in tris for v in t}
    assert min(v[2] for v in vs)==0
    bounds=[(min(u),max(u)) for u in zip(*vs)]
    print(name,bounds)
    assert all(0<=a<b<=195 for a,b in bounds[:2])
    parts.append((data,vs))
# Separating parallel planes aligned with both links. Ensure clearance between all four.
limits=[]
for data,vs in parts:
    proj=[(x-y)/sqrt(2) for x,y,z in vs]
    limits.append((min(proj),max(proj)))
gaps=[b[0]-a[1] for a,b in zip(limits,limits[1:])]
assert min(gaps)>6.8
print('Minimum projected gap in millimeters',min(gaps))
data=b''.join(p[0] for p in parts)
check(readtris(data))
dest=root/'LightTable-Manual-Plate.stl'
dest.write_bytes(b'40 inch table | Manual linkage x1 | 4 loose parts | millimeters'.ljust(80)+struct.pack('<I',len(data)//50)+data)
print(dest.name,len(data)//50,'triangles')
