"""Make one plate from the nine retrofit prints, at their supplied orientations.

Run from any folder with Python 3.10+. Reads only committed binary STLs.
"""
import itertools
from collections import Counter
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "retrofit"
OUT = HERE / "Add-ons.stl"
TRIANGLE = struct.Struct("<12fH")
LAYOUT = [
    ("P1_Bridge", 0, 0), ("P2_Crank", 82, 0),
    ("P6_Glide", 139, 0), ("T2_Plug", 139, 35),
    ("P3_Elbow", 0, 74), ("P4_Driver", 66, 74),
    ("P5_Keeper", 118, 74), ("T1_Shoe", 66, 120), ("T3_Slide", 111, 120),
]


def read_stl(path):
    raw = path.read_bytes()
    count = struct.unpack_from('<I', raw, 80)[0]
    assert count and len(raw) == 84 + TRIANGLE.size * count, path
    return TRIANGLE.iter_unpack(raw[84:])


def make_plate():
    buf = bytearray()
    boxes = []
    names = [k for k, _, _ in LAYOUT]
    assert len(set(names)) == len(names) == 9
    assert set(names) == {p.stem for p in SOURCE.glob('[PT][0-9]_*.stl')}
    for key, x, y in LAYOUT:
        edges = Counter()
        for rec in read_stl(SOURCE / (key + '.stl')):
            shifted = list(rec)
            for i in (3, 6, 9):
                shifted[i] += x
                shifted[i + 1] += y
            record = TRIANGLE.pack(*shifted)
            buf.extend(record)
            r = TRIANGLE.unpack(record)
            a, b, c = r[3:6], r[6:9], r[9:12]
            assert len({a, b, c}) == 3, key
            edges.update(((a, b), (b, c), (c, a)))
        assert all(n == 1 and edges[v, u] == 1 for (u, v), n in edges.items()), key
        bounds = [(min(t), max(t)) for t in zip(*(v for v, _ in edges))]
        assert abs(bounds[2][0]) < 0.001 and bounds[2][1] <= 25.001, key
        boxes.append(bounds)
    for a, b in itertools.combinations(boxes, 2):
        assert any(max(i[0] - j[1], j[0] - i[1]) >= 5.99 for i, j in zip(a[:2], b[:2]))
    size = tuple(round(max(b[d][1] for b in boxes), 1) for d in range(3))
    assert size == (164, 151, 25)
    count = len(buf) // TRIANGLE.size
    return b'Light Table | 9 add-ons | millimeters'.ljust(80) + struct.pack('<I', count) + buf


if __name__ == '__main__':
    OUT.write_bytes(make_plate())
    print('9 separate parts, 164 x 151 x 25 mm. Slice in mm at 100%.')
