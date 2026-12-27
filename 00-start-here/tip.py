"""Export a 60 mm test section of the real manual arm. Requires CadQuery 2.7.0."""
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
arm = cq.importers.importStep(str(HERE.parent / "manual/cad/B_Link_print_two.step"))
# Keep the end around the 220 mm pivot. Cut 50 mm before the hole center.
tip = arm.intersect(cq.Workplane("XY", origin=(210, 0, 3)).box(80, 40, 20))
tip = tip.translate((-170, 10, 0))
assert tip.val().isValid() and len(tip.solids().vals()) == 1
tip.val().exportStl(str(HERE / 'Test-tip.stl'), tolerance=.01, angularTolerance=.075, relative=False)
