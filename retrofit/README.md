# Retrofit · Keep the manual arms

[Home](../README.md) · [Print plan](../00-start-here/) · [Why we chose this design](../00-start-here/decisions.md) · [Bench tests](../bench-notes.md)

**One printer session?** [Add-ons.stl](../00-start-here/Add-ons.stl) combines plates 01 and 02. If you printed it, skip those plates and go straight to assembly. The small [test tip](../00-start-here/Test-tip.stl) is optional if the arm is elsewhere.

**For a separate holder test, use [01_SnapHolder.stl](01_SnapHolder.stl).** You can leave the original hand-operated mechanism assembled. The holder locks onto the last hole of the upper arm. The other two plates are optional. This is an untested bench prototype for the 40-inch table.

![The shoe sits under the existing orange arm. The magnet and plug fit inside the sliding cover. A second view shows how to drive the links with two motors.](Retrofit.png)

## Choose a plate

| What you want | One print at 100% in mm | Number of pieces | Footprint before brim |
|---|---|---:|---:|
| Add a screwless magnet holder | [01_SnapHolder.stl](01_SnapHolder.stl) | 3 | 58 × 63 mm |
| Replace missing manual screws with removable plastic pins | [03_HandPins.stl](03_HandPins.stl) | 10 | 64 × 41 mm |
| Motorize both original arms later | [02_MotorAdapters.stl](02_MotorAdapters.stl) | 6 | 160 × 160 mm |

All files prefixed T, H or P are individual spares for those plates. Print either the grouped plate or its individual parts. Keep the original base, spacer and both arms. Check a printed arm measures 20 mm wide by 6 mm thick, with 4.5 mm holes 220 mm apart. The base is 76 × 56 × 6 mm. If you scaled the [original plate](../manual/), measure first.

## 01  •  Snap the holder onto the free end

Use PETG, 0.20 mm layers, four walls and the supplied orientations. Try 40% infill. Start without supports. The solid top of the cover should touch the bed. Keep brim and strings out of the two spring slots. Clean up any first-layer flare on the rails. Test with an empty pocket first.

1. **Seat the shoe.** Push the peg on T1 up through the free hole. The two little upright stops face the elbow. The shoe fits around the arm with 0.35 mm of nominal room on each side.
2. **Slide on the cover.** Start at the rounded outer tip and push T3 toward the elbow, spring tips first, smooth face up. The wider foot of the cover runs inside the two tracks. Both hooks should click past the upright stops. Check that you cannot pull the cover straight back off. Stop if a rail binds or a tab shows white stress marks.
3. **Fold the arm.** With the original flush M4 × 20 mm center screw the shoe should pass about 1.8 mm above the screw tip. Check your actual build. Stop if it catches or sags. Squeeze both spring tips inward near the elbow end and slide the cover back toward the free end to remove it.
4. **Load only after testing.** With the cover upside down, put one ½ × ½ × ⅛ inch block magnet (12.7 × 12.7 × 3.175 mm, magnetized through its thickness) into the square pocket against its roof. Insert T2, the little square plug, behind the magnet. It must sit flush or slightly recessed. Hold the arm and shoe inverted so the pocket stays upright while you slide it on. Check both hooks and tug gently over a tray. The original arm closes the pocket. Nothing gets glued to the ball or drilled into the arm.
5. **Test across a sample of the floor.** First slide the holder under a thin nonmagnetic sheet with a magnetic steel ball above. Start without sand. Keep an air gap so the cover does not rub. Then add a very thin layer of sand. Actual floor thickness, bow, magnet strength and ball size determine whether the ball follows. Stop if it decouples.

**Small parts and strong magnets are dangerous if swallowed.** Keep them locked away from children and pets. The printed latch is not childproof. Do not use a damaged or loose latch. For a table in a home, use a second permanent enclosure and prevent access to the mechanism. See [CPSC magnet guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets).

## 03  •  Optional screwless hand pivots

Keep any installed metal bolts. These printed pins are for slow, unloaded hand tests only. Leave the magnet out when using them. Print PETG at 0.2 mm with solid pins, four walls and no supports. A small external brim may help the tall pin. Confirm two pins, two fork clips and six washers in your slicer.

- **Center** — Feed the shorter countersunk pin up through the base, then add a washer, lower arm and washer. Push one fork sideways into the narrow neck above the washer. The fork tips spread slightly and spring back around the shaft.
- **Elbow** — From below, use the longer pin, washer, first arm, washer, original 10 mm spacer, washer, second arm, washer and fork. Check that the underside clears your work surface.
- Make sure each clip is seated fully behind the retaining lip. Turn gently and check again. If the pin bends, the fork slides off, the plastic turns white or motion binds, revert to the original M4 hardware. Never lift the arms by these pins.

## 02  •  How the two motors work

Each shaft turns a short metal hub. The side set screw grips the shaft flat. Four screws connect the hub face to a printed bracket. The bracket grips the flat sides of the old arm to transfer rotation. A round pin through the old hole would let the arm spin freely. The first motor swings both arms. The moving elbow motor changes their relative angle. No meshing gears, belts or new long prints are required.

The motor bracket offsets the first link 38 mm to make room for the second motor. The motor axes still sit 220 mm apart. Both joints remain direct drive. The geometric reach is 440 mm from the table center. The 40 inches describe the outside of the furniture.

### Additional hardware for the powered test

| Quantity | Item |
|---:|---|
| 2 | [17HS13-0404S1 stepper](https://www.omc-stepperonline.com/download/17HS13-0404S1.pdf) or measured match. Check 42.3 mm envelope, 34 mm body depth, 5 mm D shaft projecting 20 ±1 mm, 22 mm boss, 31 mm square M3 pattern. |
| 2 | [Pololu #1998 hubs](https://www.pololu.com/product/1998), one pair. 5 mm bore, 19 × 5 mm body, four tapped M3 holes on a 12.7 mm circle. |
| 8 | M3 × 10 mm motor screws. Limit heads to 6 mm diameter and 3.5 mm tall. Check that 4 mm thread engagement clears the bottom of the tapped holes. |
| 4 each | M3 × 14 mm for P2 and M3 × 8 mm for P4. P4 recesses need heads at most 5.8 mm across and 3 mm high. |
| 2 each | M4 × 16 mm button heads up through link 1, M4 washers and locknuts. Check 2.5 mm maximum head height and 6 mm maximum combined washer and nut height. |
| 2 each | M3 × 16 mm 90° countersunk screws and M3 nylon locknuts for P5. Check 5.5 mm across flats, up to 4.5 mm nut height. |
| 4 sets | 36 mm rigid spacers, 10 mm OD and 4.5 mm ID. M4 through bolts, washers and locknuts. Try M4 × 70 mm with a 12 mm board. Limit top hardware to 4 mm high. |
| 1 set | Smooth flat board, thin bonding tape suitable for motor temperature and a low-friction PTFE glide pad under P6. Allow about a 1 m square for a full manual sweep. |
| 1 set | ESP32 controller, two adjustable current-limited stepper drivers, compatible supply, wiring, protection and stop control. See the [electrical checklist](../direct-drive/Materials.csv) for electrical rows only. |

Measure your own parts before committing. Check actual screw reach and nylon engagement. Use a stiff material suitable for measured motor temperature, five walls and 40% infill. Check bridges across the nut recesses and keep channels flat. The older direct-drive arms and their screw lengths differ from these parts.

### Assembly with power disconnected

1. Remove the two pivot screws or printed pins and the original elbow spacer. Attach motor 1 under P1 and motor 2 under P3, shafts up, four M3 × 10 per motor. Mount P1 on the four spacers above the old base through the original corner holes, 58 × 38 mm apart. Secure through the board. Allow room underneath for the nuts. Check that the motor rear and wires clear the base.
2. Set the lower edge of each hub 10 mm above its motor face, top edge 15 mm. Secure the side screw on the shaft flat. Confirm the rotating hardware clears the fixed screw heads.
3. Turn P2 and P3 grooves down. Place the first arm under both grooves. Each end uses its original hole and one M4 × 16 from below with a washer and locknut above. Keep both shaft axes on the same side of the bar. Secure P2 to the center hub with the four M3 × 14 screws.
4. Support the elbow motor. At the nominal 34 mm motor depth the rear is 27 mm above the board. P6 is 25 mm tall. Allow 0.5 mm bonding tape above and a 1.5 mm low-friction pad below. Adjust to the actual gap. The foot should carry the motor without levering up the center shaft. Keep rear hardware and wiring clear.
5. Fit the two M3 locknuts underneath P4, nylon toward the board. Attach P4 to the elbow hub with four M3 × 8 screws. Check that the heads and shaft sit below the arm bed. Seat the second arm in the top channel. Push the P5 pin down through the arm hole, then fasten its two side screws into the nuts. Check the heads sit flush. Use the empty snap holder at the far end.
6. With power disconnected, check free motion, cable slack and the foot. The moving motor cable limits travel. Do not let it wind up. The original arms are thin and may flex. Stop if a clamp shifts, a motor tips or the holder rubs. Leave the magnet, glass and sand out during initial motor tests.
7. Use the existing [wiring and jog guide](../direct-drive/WIRING.md) and [bench sketch](../direct-drive/bench/bench.ino). Looking down, start with the motor centers on a horizontal line pointing right, the first bar offset 38 mm above that line and the second bar pointing down. Check each motor separately using the short jog before a circle.

## What has been checked

The reference STEP assemblies show the nominal layout. Some hardware is simplified or omitted. The holder top is about 47.4 mm above the underside of the manual base or 107 mm above the powered board. Measure the physical prototype before choosing the floor height.

The checks cover connected closed meshes, orientation, part separation, STEP solids, rigid insertion, a simple beam estimate for the latch and sampled clearance in 16 elbow positions for both layouts. The clips, latch force, printed tolerances, wear, magnetic coupling, motor torque, heat, flex and cabling need physical tests. The manual STEP shows the original metal pivots.

To regenerate in a copy, use Python 3.12 with CadQuery 2.7.0. Run `python build.py`, `python envelope.py`, `python verify.py` and `python handpins.py` in that order. The scripts use the original manual STEP files if available and reconstruct their nominal dimensions otherwise. The STEP assemblies are for reference only.
