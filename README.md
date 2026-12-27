# Light Table • 40 inches

A two-link kinetic sand table based on [Matt G’s build](https://alwaystinkering.com/2020/01/14/diy-kinetic-sand-art-table/) and [Rob Dobson’s SCARA mechanism](https://robdobson.com/2018/08/a-new-sandbot/). The **40 inches** measure the finished outside diameter. For this version, start in **[manual](manual/)** or **[table40](table40/)**. The loose STL and Fusion files in the root belong to the smaller original mechanism.

![A full-scale two-link mockup with its base on the left, raised elbow in the middle and free tip on the right](manual/linkage.png)

## Start here

1. Download [LightTable-Motion.html](https://github.com/spiderbyte-ui/light-table/raw/refs/heads/master/LightTable-Motion.html) and open it locally in a browser. Drag the ball, swing the elbow or switch between the original and longer arms. No network or installation is needed.
2. Print the [hand-operated mockup](manual/README.md) to check reach and folding at full scale with two bolts. On a 220 × 220 mm bed, try the [single-plate STL](manual/LightTable-Manual-Plate.stl) once. For separate prints, make [one base](manual/print/A_PivotBase.stl), [two links](manual/print/B_Link_print_two.stl) and [one spacer](manual/print/C_ElbowSpacer.stl). See [how to stack the hardware](manual/pivot-stack.svg).
3. Move on to the [powered design](table40/README.md) only after checking clearance. The [guide](table40/LightTable40-Guide.pdf) includes a full-size template for comparing the base holes and 220 mm link centers. [Materials](table40/Materials.csv) and [print list](table40/Print-list.csv) cover the powered design.

| Configuration | Link spacing | Nominal reach | Long belt |
| --- | --- | --- | --- |
| Original build | 184.5 mm × 2 | 369 mm radius | 488 mm as built |
| Manual prototype | 220 mm × 2 | 440 mm radius | None |
| 40-inch powered prototype | 220 mm × 2 | 440 mm radius | 560 mm trial loop |

The theoretical maximum ball-center diameter is 880 mm (34.65 in). Start well inside this limit. The nominal 920 mm wall, 904 mm support opening and 950 mm acrylic floor leave little margin for deflection and eccentricity. Mock up the floor under load before buying the cover. Neither model is physically tested.

<img src="checks/motion.png" alt="Shoulder and elbow over the sand bed at a partially extended pose" width="420">

## Repository map

- [manual](manual/) contains the simplified linkage and a separate hardware list. Keep those parts out of the powered assembly.
- [table40](table40/) contains the original revision of the 40-inch kit, including generator, STEP solids, STLs, DXFs, guide and material lists. Its original instructions about downloading source parts can be skipped. Every referenced builder file is already available locally.
- The root and [Original Parts](Original%20Parts/) preserve all 22 builder STLs and 13 Fusion models. See [the original parts](Original%20Parts/) for the pulleys, belt separator and bracket. [Source-STLs.csv](table40/Source-STLs.csv) lists the parts to keep or replace.
- [checks](checks/) contains basic validations for this revision.

## Collaborate on this build

Open a pull request with **spiderbyte-ui/light-table** as the base repository. GitHub may initially select the original builder’s repository. Check the base before submitting. If you have write access here, work on a topic branch. Otherwise, use your own fork. The first useful measurements are the folded offset, fully extended radius and printed bore sizes.

## History and changes

Keep upstream files untouched. The builder’s last imported commit is [28aae51](https://github.com/grammesm/Sandbot-Models/commit/28aae51cde7fb91a8bf64a3abdef29501a9377a7). The original models remain at their original paths. Read the [builder’s original notes](ORIGINAL-README.md). The original snapshot has no separate license file. This fork preserves attribution and does not grant a new license for the original models.

For the next design iteration, create a branch such as `fit/elbow-v2`. Record printer, material, actual bore, pivot spacing and what rubbed in [bench notes](bench-notes.md). Regenerate the affected models there, review the diff and commit the CAD source with its exports. Keep physical measurements separate from CAD targets.

## Run checks

Run from the project root with Python 3.10 or newer and Node 20 or newer.

```sh
python3 checks/verify.py
node checks/motion.cjs
```

The checks verify the original STL file identities, the dimensions and directed edges of the new print meshes, and the endpoints and movement of both arm lengths. The Node test uses a mock drawing context unless the optional @napi-rs/canvas package is installed. Opening the HTML requires no packages.
