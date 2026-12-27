# Light Table

A steel ball rolls through a thin layer of sand, following a magnet hidden under the floor. Two arms move the magnet like a shoulder and elbow. The finished table will be **40 inches across the outside**. The two 220 mm arms give a theoretical drawing diameter of 880 mm (34.6 inches). We still need to measure the usable area.

**Current build** · We printed the manual prototype. Our next test is to snap an empty holder onto its free end and fold the arm over the center. The powered version has only been checked in CAD.

[**Print guide and plate map**](00-start-here/) · [**Why we simplified it**](#why-we-simplified-it) · [**Bench results**](bench-notes.md) · [**Help with the build**](CONTRIBUTING.md)

<img src="retrofit/Retrofit.png" width="530" alt="The screwless holder fits the existing arm. The lower diagram shows each motor moving its own joint.">

## What should I print?

| What you have | What to do |
| --- | --- |
| Just looking around | [Download the motion demo](https://github.com/spiderbyte-ui/light-table/raw/refs/heads/master/LightTable-Motion.html), open it locally and drag the tip. No printer or software setup needed. |
| Away from your manual arms | [Test-tip.stl](00-start-here/Test-tip.stl) matches the last 60 mm of an arm so you can test the latch without a full reprint. |
| Starting from scratch | Print the [four-piece manual plate](manual/LightTable-Manual-Plate.stl) once. [Assemble the base, two arms and spacer](manual/). |
| The manual arms and a few hours | Print [the three-piece snap holder](retrofit/01_SnapHolder.stl). Check it empty by hand. |
| The manual arms and one chance to print everything for the conversion | Print [the nine-piece add-on plate](00-start-here/Add-ons.stl) once. It includes the holder **and** the motor adapters. [See the layout and settings](00-start-here/). |
| Already printed the holder | Print [just the six motor adapters](retrofit/02_MotorAdapters.stl). See the [hardware list and assembly order](retrofit/). |
| Missing the two manual pivot screws | [Plastic hand pins and clips](retrofit/03_HandPins.stl) are optional for unloaded hand tests only. Keep any bolts you already installed. |

Open an STL and use **Download raw file**. Slice in millimeters at 100%. Pick one route so you don't print the same parts twice. For the whole project use **Code → Download ZIP** or run `git clone https://github.com/spiderbyte-ui/light-table.git`.

## Why we simplified it

We wanted to find out whether two arms can fold through the center and pull a ball through sand **before** buying the rest of the table. We also had a set of printed parts and limited time with a printer. Reusing the arms lets us fix a small bracket or a latch without printing two long links again.

The original machine keeps both motors at the base and takes motion out to the elbow through belts and pulleys. That keeps the moving arm light, but requires shaft fits, pulley alignment and belt tension before we can test the elbow. Our first powered experiment puts one motor at each joint. A small metal hub grips each motor shaft and bolts to a bracket that grips the arm. The base motor swings both links. The elbow motor turns just the outer link.

**What we give up** · The elbow now carries a motor. Its sliding foot can drag, its cable limits rotation, and direct drive gives us no gear reduction. The holder can snap on because it only has to stay in place. Motor brackets still use screws because they have to transmit torque every time the arms reverse.

**What would change our minds** · If the arms sag or the foot drags, check support height and stiffness. If the motors still miss steps at low speed after checking the hubs and friction, try reduction. If the cable or moving weight limits the patterns, revisit the belt design. [See the decisions and test sequence](00-start-here/decisions.md).

## Where things live

| Folder | What belongs here |
| --- | --- |
| [00-start-here](00-start-here/) | Print plan, labeled plate, design decisions and the combined STL |
| [manual](manual/) | Starting linkage, bolt order and editable arm geometry |
| [retrofit](retrofit/) | Current build. Snap holder, hand pins, motor adapters, STEP models and individual replacement parts |
| [direct-drive](direct-drive/) | Alternate powered build with dedicated arms. We share its [motor gauge](direct-drive/DD00_Fit.stl), [wiring notes](direct-drive/WIRING.md) and [ESP32 bench sketch](direct-drive/bench/bench.ino) |
| [table40](table40/) | Earlier belt-driven 40-inch design, full table guide and belt-specific shopping list |
| [Original Parts](Original%20Parts/) | Source models from the smaller Sandbot. The 184.5 mm arms and original gears are reference parts |
| [checks](checks/) | Model and motion checks. See [how to run them](CONTRIBUTING.md#checks) |

## A useful first contribution

Try the empty holder on a printed arm. Do both catches engage? Does it clear the center screw when folded? Add measurements and the filament you used to [bench notes](bench-notes.md). Send a pull request to **spiderbyte-ui/light-table → master**. [Contributor guide](CONTRIBUTING.md)

Keep small parts and magnets away from children. The snap cover is a prototype. A household table needs a secured enclosure. [Magnet safety](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets)

Based on [Matt G's build](https://alwaystinkering.com/2020/01/14/diy-kinetic-sand-art-table/), [Sandbot-Models](https://github.com/grammesm/Sandbot-Models/tree/28aae51cde7fb91a8bf64a3abdef29501a9377a7) and [Rob Dobson's SCARA](https://robdobson.com/2018/08/a-new-sandbot/). [Original notes](ORIGINAL-README.md) · [Source inventory](table40/Source-STLs.csv). The imported models have no separate license file. This fork grants no new license for them.
