"""Run 'python checks/verify.py'. Standard library only. Verify the unmodified project baseline."""
import csv, hashlib, math, struct, zipfile
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
src=root
def check_mesh(p,dims):
    data=p.read_bytes()
    n=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+50*n and n>0,p
    edges=Counter()
    coords=set()
    for rec in struct.iter_unpack('<12fH',data[84:]):
        a,b,c=rec[3:6],rec[6:9],rec[9:12]
        assert len({a,b,c})==3
        coords.update((a,b,c))
        edges.update([(a,b),(b,c),(c,a)])
    assert all(k==1 and edges[(v,u)]==1 for (u,v),k in edges.items()),p
    actual=[max(axis)-min(axis) for axis in zip(*coords)]
    assert all(math.isclose(x,y,abs_tol=.03) for x,y in zip(actual,dims)),(p,actual)
    print(p.name,n,'triangles')
for p in src.glob('*.f3d'):
    assert zipfile.is_zipfile(p),p
assert len(list(src.glob('*.f3d')))==13
with open(root/'table40/Source-STLs.csv',encoding='utf-8-sig') as f:
    rows=list(csv.DictReader(f))
    assert len(rows)==22
    for row in rows:
        data=(src/row['File']).read_bytes()
        assert hashlib.sha1(('blob %d\0'%len(data)).encode()+data).hexdigest()==row['Git blob ID']
with open(root/'table40/Print-list.csv',encoding='utf-8-sig') as f:
    rows=list(csv.DictReader(f))
    assert len(rows)==11
    for row in rows:
        check_mesh(root/'table40/Print'/row['Part'],[float(row[k]) for k in ('Bed X mm','Bed Y mm','Height mm')])
for p,dims in zip(sorted((root/'manual/print').glob('*.stl')),[(76,56,6),(175.56,175.56,6),(13,13,10)],strict=True):
    check_mesh(p,dims)
print('Source files present. All 14 new meshes have paired directed edges and expected bounds.')
