# Manual build · Start with the two arms

[Home](../README.md) · [Print plan](../00-start-here/) · [Next step, add the holder](../retrofit/)

**Already printed this?** Reuse the base and both links. The [snap holder](../retrofit/01_SnapHolder.stl) fits the tip. If you do not have the bolts below, try [removable printed pins](../retrofit/03_HandPins.stl) for unloaded hand motion. [Pin assembly order](../retrofit/README.md).

Check the motion and the space under a 40-inch table before committing to the drive. Make one base, **two copies of the same link** and one spacer. For the motor conversion, keep these links and use the retrofit brackets. The earlier belt mechanism uses different joints.

![A full-size manual test arm. The teal link pivots on the base. The orange link rides on the spacer above the elbow.](linkage.png)

**Single print** • [LightTable-Manual-Plate.stl](LightTable-Manual-Plate.stl) contains all four pieces laid flat for one print. The footprint is 194.6 × 194.6 mm before a skirt or brim. A 220 × 220 mm bed is a reasonable starting point. Confirm the slicer shows four loose parts with space between them. Print once, then assemble the joints. Use one color if you like. The colors in the rendering distinguish the links.

**Separate prints** • Use the files below if the full plate will not fit or if you are printing the links in different colors. If you have already printed the full plate, skip these copies.

| Print file | Copies | As placed, mm |
| --- | --- | --- |
| [Pivot base](print/A_PivotBase.stl) | 1 | 76 × 56 × 6 |
| [Link](print/B_Link_print_two.stl) | 2 | 175.6 × 175.6 × 6 per print |
| [Elbow spacer](print/C_ElbowSpacer.stl) | 1 | 13 × 13 × 10 |

Use millimeters and 100% scale. PLA, 0.20 mm layers, four walls and 30% infill are a starting point. The links lie diagonally. Inspect the small overhang at the base countersink. If the bed is short, make two flat 240 × 20 × 6 mm strips from scrap instead. Place a 4.5 mm hole on the centerline 10 mm from each end (220 mm between holes). The plate and spacer still fit.

## Bench hardware

- One M4 × 20 mm flat-head machine screw, 90° countersink. Check for a flush head on the bottom of the plate.
- One M4 × 35 mm button-head screw for the elbow.
- Two M4 nylon-insert locknuts and six flat M4 washers, about 0.8 mm thick. Thin plastic washers help the joints turn.
- Removable mounting tape or flush fasteners for a flat scrap sheet or cardboard test surface. Allow at least 1 m of open space. No magnets or motors.

## Assembly

![Exploded views of the shoulder and elbow. The center has two washers and the elbow has four, with a spacer between the links.](pivot-stack.svg)

1. Mark the center and draw three circles of radius 440, 452 and 460 mm. They represent maximum tip travel, the inner edge of the deck ledge and the light wall. Add the 508 mm furniture radius if space permits.
2. Insert the short screw into the base from the countersunk side. Set the base on the mark with the threaded end up. Fix it flat using tape underneath. Keep attachment hardware clear of the bottom link.
3. At the center, stack a washer, the first link, a washer and a locknut. Hold the screw head while you set the nut. Keep the joint free to rotate without noticeable sideways play. Attach the base to the board after adjusting the nut if you need access underneath.
4. At the elbow, run the longer bolt up from below. Stack one washer, the first link’s free end, a washer, the 10 mm spacer, a washer, the second link, a washer and a locknut. Verify the nylon inserts engage. Lift the base on a flat pad if the elbow screw head drags.
5. Keep the second link’s tip hole empty. Use it as a sight. Hold the elbow and drag the free end over the drawing. Fold it back above the center, then unfold and sweep the 440 mm circle. If it sticks, check bolt length, spacer height and nut tension before sanding anything.
6. Record the reach and folded offset in [bench notes](../bench-notes.md). Once the empty arms fold freely, [try the empty holder](../retrofit/) and repeat the fold. Motor torque, moving clearances and magnetic coupling need separate tests.

To edit the geometry, open the [STEP solids](cad/) or run `python build.py` with CadQuery 2.7.0 in a copy of this folder. The script regenerates all three files in both formats. Then run `python plate.py` to rebuild the grouped STL. Check the placement if you change any dimensions.
