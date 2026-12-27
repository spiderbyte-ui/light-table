# Alternative · Dedicated direct-drive arms

[Home](../README.md) · [Current retrofit](../retrofit/) · [Print plan](../00-start-here/)

**If you have manual arms, use the [retrofit](../retrofit/) instead of printing DD01–DD05.** The [gauge](DD00_Fit.stl), [bench sketch](bench/bench.ino) and [wiring guide](WIRING.md) are shared. The dimensions, screw lengths and arm parts below apply to the dedicated DD1 set.

A belt-free bench prototype for a **40-inch outside diameter** table. Both motors point up. The fixed motor swings the teal link. The motor under its far end turns the orange link. The magnet travels beneath the sand floor. A sliding foot under the moving motor carries its weight on a smooth board. No belt, gearbox, slip ring or separate joint bearing is included in this trial.

![Direct drive assembly shown at the right-angle starting pose](assembly.jpg)

**Start with [DD00_Fit.stl](DD00_Fit.stl).** Compare the print against one motor and one hub before spending time on the arms. This design is untested on hardware. A [materials checklist](Materials.csv) separates the purchases by stage. This folder stands alone. The earlier manual and belt-driven parts use different connections.

**Try the mechanism on screen** • Download [DD1-Motion.html](DD1-Motion.html) and open it in a browser. Drag the elbow or tip, or run the 52 mm circle. Only the circle corresponds to the bench sketch. The manual controls explore the theoretical workspace. They ignore cable limits.

## 1   Print the gauge

![Test the motor on the wide end and the hub on the narrow end](gauge.jpg)

Use millimeters at 100%, 0.20 mm layers and four walls. PLA is fine for this unpowered test. Remove any first-layer lip. The gauge is 8 mm thick.

1. **Wide end** • Pass the motor shaft and locating boss up through the large opening. The motor face should seat flat. All four M3 × 12 screws should start by hand without pulling the print sideways. The holes are 31 mm apart on each side.
2. **Narrow end** • Hold the loose metal hub under the four close holes. Its threaded holes are 6.35 mm from the center. Start all four M3 × 12 screws from above. Confirm they clamp without projecting through the far face. The middle hole is clearance for the shaft. The hub's radial set screw grips the flat.
3. Test the hub on the unpowered shaft. Check that its underside can sit 10 mm above the motor's front mounting face, putting its top at 15 mm. Verify the radial screw lies on the shaft flat. Remove the gauge. Never run the motor with this gauge installed.

Use the [motor drawing](https://www.omc-stepperonline.com/download/17HS13-0404S1.pdf) and [hub drawing](https://www.pololu.com/file/0J665/1998-5mm-m3-hub-dimensions.pdf). NEMA 17 alone does not specify the shaft, motor depth or winding. If your motor differs, measure it and adapt the CAD before committing to the remaining prints.

## 2   Print one of each part

| File | As supplied in mm | Purpose |
| --- | --- | --- |
| [DD00_Fit.stl](DD00_Fit.stl) | 71 × 47 × 8 | Disposable gauge only |
| [DD01_Base.stl](DD01_Base.stl) | 78 × 78 × 6 | Fixed motor plate |
| [DD02_Shoulder.stl](DD02_Shoulder.stl) | 202.44 × 202.44 × 8 | First link and second motor mount |
| [DD03_Forearm.stl](DD03_Forearm.stl) | 186.21 × 186.21 × 12 | Second link with raised tip and rib |
| [DD04_Lid.stl](DD04_Lid.stl) | 18 × 34 × 5 | Magnet cover, pocket faces up for printing |
| [DD05_Glide.stl](DD05_Glide.stl) | 25 × 25 × 15 | Shim under elbow motor |

The two arms lie diagonally. Check brim and printer exclusion zones, especially on a 220 mm bed. Keep the whole arm flat. Never shrink the model. Use a stiff material compatible with actual motor temperature. Start with five walls, six top and bottom layers and 35–45% infill for the arms. Inspect short bridges over the nut recesses and countersinks. Check for warping. The lid prints upside down and flips for assembly.

## 3   Build it unpowered

Use a flat workboard with clearance for fasteners underneath. A roughly one-meter square gives room for the entire sweep. Measure Z up from its top face. The table top and the test board are different surfaces.

| Height | Feature |
| --- | --- |
| 0 mm | Smooth board under the glide |
| 36 mm | Motor 1 face and base underside on four 36 mm standoffs |
| 46–51 mm | Hub 1 |
| 51–59 mm | Teal link with motor 2 face against its underside |
| 61–66 mm | Hub 2 |
| 66–74 mm | Orange link at the motor hub |
| 78–83 mm | Lid over raised magnet pad |

1. Center the base and transfer the **four outer holes** to the board, 62 mm square. Drill to suit your M4 fasteners. Mount motor 1 from underneath with four M3 × 10 screws. Raise the base on four 36 mm spacers. Clamp the M4 hardware with heads on top. Check that the motor leads can exit sideways.
2. Bolt motor 2 under the large end of the teal link with four M3 × 12 screws. Route its leads toward the base along the underside using the two pairs of slots. Allow a loose service loop outside the center hardware and inside the glide track. Keep the cable clear of the pad and both shafts.
3. Install both hubs on the shaft flats at the heights above. Use a 1.5 mm hex key on the supplied set screws. Confirm clearance by turning each by hand. Support the elbow while fastening the narrow end of the teal link to hub 1 with four M3 × 12 screws from above. The forearm attaches to hub 2 the same way with its rib facing up.
4. **Fit the foot before letting the arm hang.** With the shoulder level, measure from board to the flat back of motor 2. Subtract the measured pad and bonding thicknesses. This is the required printed glide height. Nominally 17 − 1.5 − 0.5 = 15 mm. Correct the height with shims or change PUCK in the generator. Attach it centrally to a clean, flat motor back with the slick pad facing the board. Avoid vents, rear shaft projections and screw heads. Confirm light, continuous contact throughout the sweep. A tall foot pries up the shaft. A short one leaves the hub carrying the elbow.
5. Fit the **empty** cover first. Insert two M3 locknuts in the hex recesses from underneath the tip with the nylon toward the board. Flip the cap pocket down. Two M3 × 16 flat-head screws enter from above. Both heads must sit flush. Check nylon engagement and no protrusions below the arm.
6. Sweep both joints gently with power disconnected. Check that the orange tip folds over the first hub and clears the screw heads and wire ties. The axial gap over modeled 3.5 mm screw heads is 3.5 mm. Inspect clearance under load. Mark the locations of the hubs and shafts with a paint witness line to spot slipping.

**Limits** • Each link measures 220 mm from axis to axis. The tip can reach 440 mm, giving 34.65 in of theoretical drawing diameter. With the earlier 452 mm ledge radius, the outer edge of the tip can approach within 2.37 mm. Eccentricity, deflection and fasteners can use up that margin. Begin at the bent starting pose. Keep experimental tip paths inside 410 mm until clearance is measured, including manual or fault motion. A software radius limit alone cannot guarantee clearance. The earlier belt mechanism's deck height does not transfer to this design.

## 4   Run a small motor test

See [Wiring and first motion](WIRING.md). Use the arm without a magnet, sand or floor first. The first checks are a 4.5° jog of each motor and one 52 mm diameter circle. The controller has no homing or encoder. A cable loop only accommodates limited shoulder motion. Never run repeated full revolutions. This is a supervised test, not a continuous pattern player.

## 5   Only then try a floor sample

Keep loose magnets, balls and fasteners locked away from children. Keep fingers and cables clear of moving joints. Use tool-fastened covers over the mechanism and the ball before household use. See [CPSC magnet guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets).

With power off, secure the specified magnet under the cover. Confirm it stays trapped. Measure the actual highest point over the entire path. Support a small sample of the intended floor with a clear gap above that point. Start with at least 2 mm air clearance for the sample. Check the gap with the ball in place because magnetic force can lift the tip. Test magnetic coupling across the 1.55 mm nominal cap roof, air, floor and liner. Add a thin dusting of sand last. Keep the ball contained. Stop if the deck bows into the lid, the ball loses the magnet, the foot lifts or drags, the motors get hot or the hubs slip. This model does not validate final glass, furniture or floor support.

## Edit and verify

Open [the STEP assembly](DD1_Assembly_VIEW_ONLY.step) as a spatial reference. The six individual STEP files are in design coordinates. **Slice only the STLs.** The CAD assembly models the motor and screw envelopes, extended shafts, hubs, spacers and cover. It omits wires, threads, set screw protrusions, lid fasteners and the table enclosure. The rendering illustrates cable routing.

Regenerate in a copy of this directory using Python 3.12 and CadQuery 2.7.0. The generator overwrites CAD and print exports. If you change link length, also update the preview, sketch, dimensions and tests.

```sh
python3 -m pip install cadquery==2.7.0
python3 generate.py
python3 verify.py
node test_motion.cjs
g++ -std=c++17 test_bench.cpp -o /tmp/dd1 && /tmp/dd1
```

At defaults, checks cover mesh connectivity and winding, solid volume, STEP import, 15 nominal elbow poses and the preview and pulse paths. Physical shaft loads, motor torque in motion, print fit, heat, friction, magnetic forces, flex and cable routing remain open tests. Record the actual motor, pad stack, bed, fit and any missed steps before revising the design.
