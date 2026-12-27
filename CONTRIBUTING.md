# Help build Light Table

[Start here](00-start-here/) · [Why we simplified it](00-start-here/decisions.md) · [Bench notes](bench-notes.md)

**A measurement is enough for a first contribution.** Try the empty latch, measure its clearance or record which printer settings worked. You can edit [bench-notes.md](bench-notes.md) on GitHub and propose the change without installing CAD.

## Work on the right version

Use **spiderbyte-ui/light-table**, branch **master**, as your starting point and pull request destination. This project is a fork. Check the base repository before submitting so changes reach the table project here. If you don't have write access, fork this repository first and clone your fork.

```sh
git clone https://github.com/spiderbyte-ui/light-table.git
cd light-table
git switch -c fit/holder-clearance
```

Use your fork's URL for the first line if you created one. After editing, check the changes, stage only your files, commit and push your branch. For example, to share one measurement, run these commands.

```sh
git diff
git add bench-notes.md
git commit -m "Measure the empty holder on the manual arm"
git push -u origin fit/holder-clearance
```

Open a pull request on GitHub. State the part and the problem, show the result, and label anything still untested. Leave the original builder's models unchanged.

## Make a change

| Folder | What to edit | What to regenerate |
| --- | --- | --- |
| [manual](manual/) | Arm and base dimensions in build.py | Run build.py then plate.py. Run `python3 00-start-here/tip.py` from the root after changing the arm. Check the adapter fit and tip dimensions. |
| [retrofit](retrofit/) | Brackets and latch in build.py, optional pins in handpins.py | Run build.py, envelope.py, verify.py, then handpins.py in that folder. Rebuild the combined plate from the root with `python3 00-start-here/plate.py`. |
| [direct-drive](direct-drive/) | Dedicated arm design, controller tests and motion preview | Follow the [direct-drive checks](direct-drive/README.md#edit-and-verify). Record any effects on the retrofit. |
| [table40](table40/) | Earlier belt version only | See the [belt design guide](table40/README.md). Keep the plate and pulley choices together. |

STLs go to the slicer. STEP files open in CAD. Assembly STEP files marked VIEW_ONLY or DO_NOT_PRINT are for inspection. The HTML demos run locally. The Arduino sketch is for supervised bench tests. The .f3d files belong to the source design.

## Checks

From the root with Python 3.10+ and Node 20+, run the following. These checks need no CAD tools.

```sh
python3 checks/verify.py
node checks/motion.cjs
node direct-drive/test_motion.cjs
```

To work on models, use a separate working copy. The generators overwrite their exports. Use Python 3.12 with CadQuery 2.7.0. Open the regenerated parts and inspect the diff. For the full controller and CAD checks, follow the guides in the table. A passing simulation cannot confirm real fit, retention, magnet strength or motor torque.
