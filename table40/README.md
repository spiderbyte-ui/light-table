# Earlier design · Belt-driven 40-inch table

[Home](../README.md) · [Current build](../retrofit/) · [Why we are trying direct drive](../00-start-here/decisions.md)

**Reference for the belt version.** This parts list, PDF, frame and arms go together. If you are converting the manual arms, follow the [retrofit hardware list](../retrofit/README.md#additional-hardware-for-the-powered-test) instead.

Open **LightTable40-Guide.pdf** first. The last page is a US Letter landscape template for comparing the base and pivot spacing at actual size. Print from the **Print** folder at 100% in millimeters. Use the supplied orientation.

## The shortest useful visit

1. Take a 15 × 21 × 4 mm bearing, M3 × 10 flat-head screw with 90° head and nut, and calipers. Print **01** and **04**. For the center pocket, turn the gauge over. The star post fits the lower center gear, and the flat post fits the elbow gear. Use the two round sections to check the bearing bore.
2. Use the original drive parts in [Original Parts](../Original%20Parts/) in this fork. Print the two mating gears as test pieces and check the 560 mm loop on the actual upper center and elbow pulleys. The 220 mm dimension is a starting point. Try a temporary adjustable jig before locking in the link length. Do not force the belt over a flange.
3. With good fits, prioritize **02** and **03**. Both print face-down with their shafts up. If the usable bed dimension is under 196 mm, inspect brim and exclusion zones. A shorter bed can still make the gauge, cup, gears and most frame parts. Never shrink these parts to fit the plate.
4. If time allows, print one each of **06** and **07**, two **08** retainers, two **09** pads, four **10** spacers and one trial **11** shim. Try two **05** LED segments before printing a full set of 16. Seal their seams. Do not fasten structural loads to the light wall.

## What is in the folders

- **Print** holds 11 new prototype STLs. **Print-list.csv** has quantities, as-oriented sizes and mesh checks. Volume is geometric solid volume, not the slicer's filament estimate.
- **CAD** has one editable STEP solid per part. **Layout_DO_NOT_PRINT.step** gives the envelope at full reach with the two arms, base plates, cup, magnet, ball, floor, light wall, ledge, rim and cover. Hide the cover and floor for an unobstructed view. Pulleys, bearings, motors, belts, fasteners, sensor mounts, service base and legs are omitted. Cover thickness is a visual placeholder. Have a glazier specify actual glass and support for the finished table.
- **Cut** contains the two plates and one retainer outline as nominal 1:1 DXFs for 5 mm stock. Cut two retainers. Cutter compensation, countersinks and bearing fit require a scrap test. The 21.30 mm printed clearance can be too loose for precision cut sheet. Measure kerf and actual bearings before setting the finished hole size. Use a stable frame for permanent assembly.
- **Materials.csv** has the staged parts checklist. Electronics follow the legacy reference architecture. Its exact PCB and firmware toolchain have not been built here. Confirm availability and schematic before purchase. Choose rated leg supports to suit final height and weight.
- **Source-STLs.csv** contains all 22 source mesh measurements, links, grouping and Git object IDs. Dimensions are as exported and can differ from the minimum slicer footprint. Shell counts are measured before repairs. For the source models, see the [original parts index](../Original%20Parts/README.md).
- **LightTable.py** generates the new models. **GetSourceParts.py** is an optional download helper.

## Original parts needed

If you have this entire fork, the ten original STLs used below are already present. If you only have the table40 folder, [download the original repository ZIP](https://github.com/grammesm/Sandbot-Models/archive/28aae51cde7fb91a8bf64a3abdef29501a9377a7.zip) or use the individual links below. Do not print the old arms, magnet holder, light strip holder or frame alongside the replacements. The two frame sets have different mounts. The five optical parts assume the builder's type of slotted sensors. Expect some mount changes at this radius.

Alternatively, with Python 3 and internet access, run `python GetSourceParts.py` from the unpacked folder to retrieve just these ten source STLs. The script checks their Git IDs and leaves any existing file unchanged. It has been checked against source bytes locally. Browser links work independently of Python.

### Drive

- [Original Parts/ElbowGear.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Original%20Parts/ElbowGear.stl)
- [Original Parts/LowerCenterGear.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Original%20Parts/LowerCenterGear.stl)
- [Original Parts/UpperArmBracket.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Original%20Parts/UpperArmBracket.stl)
- [Original Parts/UpperCenterGear Belt Separator.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Original%20Parts/UpperCenterGear%20Belt%20Separator.stl)
- [Original Parts/UpperCenterGear.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Original%20Parts/UpperCenterGear.stl)

### Optical

- [Elbow Clip Optical Endstop v5.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/Elbow%20Clip%20Optical%20Endstop%20v5.stl)
- [bottom gear lock optical limit v2.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/bottom%20gear%20lock%20optical%20limit%20v2.stl)
- [lower optical limit switch holder v3.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/lower%20optical%20limit%20switch%20holder%20v3.stl)
- [upper sensor arm v1.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/upper%20sensor%20arm%20v1.stl)
- [upper sensor holder v1.stl](https://raw.githubusercontent.com/grammesm/Sandbot-Models/28aae51cde7fb91a8bf64a3abdef29501a9377a7/upper%20sensor%20holder%20v1.stl)

## Iterating with CAD

Use a copy of this folder. Import a STEP solid into your CAD program for a local edit. To regenerate the full set, use Python 3.12 with CadQuery 2.7.0 and ezdxf. Run these commands in an isolated Python environment.

```sh
python -m pip install cadquery==2.7.0 ezdxf==1.4.5
python LightTable.py
```

The generator overwrites the STLs, STEPs and DXFs in that copy. The PDF and CSV files describe only the original defaults. The model parameters at the top of LightTable.py include belt pitch length, empirical center correction, round journal diameter, elbow flats, bearing socket and magnet pocket. The 12-point tip is separate from the round journal. Change the tip radii inside spline() for a spline-specific correction.

With two 60T pulleys and 2 mm pitch, nominal C = (belt length in mm − 120) / 2. Match both link lengths and the two firmware maxVal entries. Do not use a firmware scale error to compensate for a different safe drawing radius. Limit the pattern instead. Check the belt with the real pulleys. The prototype has a fixed arm spacing, so it may need a revised print or a belt guide. [Rob’s assembly article](https://robdobson.com/2018/08/a-new-sandbot/) includes alternative guides. Check their fit with this bracket before use.

## What was checked

The source STL bytes matched their Git object IDs at Sandbot-Models revision 28aae51. Sections through the belt surfaces showed 60 teeth on each of the three large gears. The original measured shoulder-to-elbow and elbow-to-magnet pitches were 184.5 mm. The 184.5 mm version can also run inside a larger table if roughly 29 inches of theoretical travel is acceptable.

Every new STL has one closed, consistently oriented shell with positive volume and no zero-area triangles. STEP solids were reopened. The layout was screened for solid interference at full extension. The two arm solids showed no common volume at 0°, 45°, 90°, 135°, 165°, 178° and 180° relative angles. This excludes hardware, deflection, axial play and cables. The nominal cup center reaches 440 mm. At that radius the ±9 mm corners of the cup sweep to about 449.1 mm against a 452 mm ledge radius. Center the robot carefully. If contact appears, increase ledge clearance or shorten the mechanical reach. Do not depend only on pattern limits during homing.

This earlier belt assembly has no recorded physical tests. Check the complete mechanism by hand before powering it. Secure magnets and remove accessible small parts. Keep children away from the test area and use a retained cover and tool-fastened access panel.

## References

- [Matt G, Always Tinkering, DIY Kinetic Sand Art Table](https://alwaystinkering.com/2020/01/14/diy-kinetic-sand-art-table/) and [setup notes](https://alwaystinkering.com/2021/03/12/setting-up-and-configuring-the-sandbot/)
- [Matt G’s Sandbot-Models](https://github.com/grammesm/Sandbot-Models) and [Rob Dobson’s original SCARA design](https://github.com/robdobsn/SandTableDesignScara)
- [Firmware geometry logic](https://github.com/robdobsn/RBotFirmware/blob/9c4fd676abff5cfc57bff6335de0ea7ee2504877/PlatformIO/src/RobotMotion/Robots/RobotSandTableScara.cpp)
- [Gates timing belt geometry](https://www.gates.com/content/dam/documents-library/installation-guides/BeltSizingGuide.pdf), [Phidgets 560 mm belt](https://www.phidgets.com/?prodid=822) and [reference motor dimensions](https://www.omc-stepperonline.com/nema-17-bipolar-1-8deg-26ncm-36-8oz-in-0-4a-12v-42x42x34mm-4-wires-17hs13-0404s1)
- [CPSC magnet safety](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets)
