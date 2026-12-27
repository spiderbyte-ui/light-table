# Why try the simpler mechanism first?

[Project home](../README.md) · [Print plan](README.md) · [Test log](../bench-notes.md)

**Question for this prototype** — Can two 220 mm arms keep a magnet close enough to a flat floor to draw reliably, from the center outward? The furniture, lights and full pattern library can wait until we can answer that.

## Where the motion comes from

A motor shaft turning inside a loose round hole would spin without driving the arm. Each shaft needs a connection that turns with it. We use a metal hub whose side screw bears on the flat of the shaft. Four small screws join that hub to a printed bracket. The channel in the bracket holds the flat sides of the arm.

The **base motor** is fixed to the board. It sweeps the first link and carries everything attached to it. The **elbow motor** travels with that link and bends the second one. Bend the joint and the magnet comes inward. Straighten it and the magnet reaches farther out. The controller can combine those two moves to draw curves.

[Open the animated motion study locally](https://github.com/spiderbyte-ui/light-table/raw/refs/heads/master/direct-drive/DD1-Motion.html). This is a geometric preview. It doesn't measure motor loads, foot friction or cable travel.

## What changed and why

| Decision | Why it helps now | What to watch |
| --- | --- | --- |
| Keep the [manual links](../manual/) | Both are already printed. A bad fit costs one small reprint. | Thin links can bend. If they flex, measure the tip height before trying the [stiffer arm design](../direct-drive/). |
| Snap the holder onto the unused hole | It locates the magnet without drilling or gluing the arm. We can swap the cap separately. | Printed springs vary. Check both hooks first and keep the magnet out during fit tests. |
| Put one motor at each joint | Removes the long belt, gear train and belt tension adjustment from the first powered test. | The moving elbow needs a glide and flexible wiring. Watch for drag, sag and cable winding. |
| Keep metal hubs and fasteners | A reliable shaft connection makes slipping easier to diagnose. | A loose hub can mimic a missed motor step. Mark the hub and shaft and check for relative movement. |
| Keep the [belt drawings](../table40/) | Both motors can stay on the base if carrying a motor proves too heavy. | Pulleys and bearings add alignment work. A belt move would require different arms and hardware. |

## What to try, in order

1. **Hand motion.** With no magnet, fold over the center, extend and sweep. Record the actual reach, clearance above the center screw and any rubbing. 440 mm is a geometric target. A 40-inch tabletop does not imply a 40-inch drawing.
2. **Magnetic coupling.** With metal pivots and a secure holder, test a small piece of the proposed floor by hand. Check whether the ball follows with an air gap, first dry and then through a dusting of sand. If it loses the ball, address the gap or floor stiffness before changing motors.
3. **Drive.** Remove the magnet. With the elbow supported and wiring slack, use the [single-joint jog tests](../direct-drive/WIRING.md). Start slowly. Mark the start and check whether each axis comes back. Stop at the first bind or twisted cable. Never spin the wired elbow indefinitely.
4. **Repeatability.** Check the short circle, then try the floor sample under supervision. If return marks drift, isolate hub slip, drag and reduced torque before printing a new transmission. A gear reduction can increase output torque and reduce distance per motor step, at the cost of speed and potential play when reversing.
5. **Furniture.** Measure the real swept envelope, highest moving part, floor bow and clearance under load. Use these measurements to size supports and the enclosure before ordering a cover.

Record observations in the [test log](../bench-notes.md) even if something fails. A measured failure gives the next person a specific part to improve.
