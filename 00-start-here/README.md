# What to print while you have a printer

[Project overview](../README.md) · [Why this version](decisions.md) · [Assembly and hardware](../retrofit/README.md) · [Record a test](../bench-notes.md)

**Already have the two manual arms?** Save them, the base and the spacer. You can add the magnet holder by itself. When you add motors, you'll reuse the base and both arms and set the old pivots and spacer aside.

**Starting with no parts?** Print [the manual plate](../manual/LightTable-Manual-Plate.stl) once and [assemble it](../manual/). It needs about 195 × 195 mm of actual bed space before a brim. The [individual prints](../manual/print/) fit smaller beds.

## Choose one print plan

| Printer access | Print these | Stop here if… |
| --- | --- | --- |
| Several days | First [01_SnapHolder.stl](../retrofit/01_SnapHolder.stl). Test the fit. Then [02_MotorAdapters.stl](../retrofit/02_MotorAdapters.stl). | The latch binds, the arm is a different size or the motor dimensions differ. Adjust the affected part before repeating it. |
| One session | [**Add-ons.stl**](Add-ons.stl) contains all nine parts above. [Download raw STL](https://github.com/spiderbyte-ui/light-table/raw/refs/heads/master/00-start-here/Add-ons.stl). | Your slicer shows fewer than nine separate shells or they don't fit. Use the two plates instead. |
| Already printed both sets | Check the parts against the picture. Use the [individual STLs](../retrofit/) for replacements. | Everything fits. Save the remaining filament. |

![Labeled plan of the nine pieces. Orange means holder and teal means motor adapters.](plate-map.png)

### First session · Check the fit

- Print at 100% in millimeters, 0.20 mm layers. Try PETG and four walls for the flex tabs. Keep all parts facing as supplied. The slider prints with its square pocket up. Start without supports on the three holder pieces.
- The combined plate spans **164 × 151 × 25 mm** before any brim or skirt. For the motor parts try five walls and 40% infill. Check the first layer, small bridges, spring gaps and nut pockets in the slicer. Use its time and material estimate for your printer. Confirm the material tolerates the motor temperature before running it.
- Check the old arm is 20 mm wide and 6 mm thick. Its free hole is 4.5 mm. Put the T1 peg up through that hole. Slide T3 toward the elbow. Verify both catches engage, then try sliding it back without squeezing. It should stay put. Fold over the center screw and check for rubbing. Leave T2 and the magnet out for this test.
- If the arms are at home, print [Test-tip.stl](Test-tip.stl). It is a 60 × 20 × 6 mm slice from the original CAD with the same hole and round end. Use it to check the latch and adapter grooves. Your original printer's tolerances may differ. This little piece is a gauge only.

### Second session · Check the drive interface

- Have the motors and hubs? Try the shared [DD00 fit gauge](../direct-drive/DD00_Fit.stl) before a longer print. Check the boss, shaft flat and screw pattern. The [retrofit hardware list](../retrofit/README.md#additional-hardware-for-the-powered-test) specifies the actual motors and hubs. A NEMA number alone does not determine the fit.
- Without the hardware, treat the adapters as a trial. Fit the manual arm in the P2 and P3 grooves and try P4 with P5 on the second arm. The 25 mm P6 glide is provisional until you measure the motor height and pad.
- Skip the older gears, belts and DD01–DD05 prints. The plastic [hand pin kit](../retrofit/03_HandPins.stl) is useful only if you're missing manual bolts. Use those pins unloaded, without a magnet.

### Last session · Leave with a complete set

Count T1–T3 and P1–P6. Bag the little plug with its cover and separate the motor adapters. If a spring broke or a channel is too tight, reprint only that part. Write down the printer, material and results in [bench notes](../bench-notes.md). Keep magnets and small parts out of children's reach.

[Assembly pictures and hardware](../retrofit/README.md) · [What to test next](decisions.md#what-to-try-in-order)
