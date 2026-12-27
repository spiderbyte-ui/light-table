# DD1 • Two-axis bench test

Use [bench/bench.ino](bench/bench.ino) only with the hardware and orientation below. It drives a small, reversible range around a manually aligned starting position. No automatic startup, homing, limit sensors, torque feedback, cable unwinding or obstacle detection. The sketch was tested against simulated GPIO. It has not been flashed or run on a physical board.

## Wire with power removed

Use the original ESP32-WROOM-32 series on a DevKitC V4 and two Watterott TMC2209 SilentStepStick boards with variable logic supply, labeled A and B. Match printed pin names to the [driver diagram](https://learn.watterott.com/silentstepstick/pinconfig/tmc2209/). Different carriers can have reversed layouts, fixed logic levels, jumpers or other current-sense resistors. Do not interchange by socket shape. Use secure terminals and insulate the wiring.

| Signal | Driver A • fixed | Driver B • elbow |
| --- | --- | --- |
| STEP | GPIO25 | GPIO32 |
| DIR | GPIO26 | GPIO33 |
| EN / ENN active low | Shared enable line | Shared enable line |
| VIO | ESP32 3V3 | ESP32 3V3 |
| GND | ESP32 and DC supply negative | Same ground |
| VM | Fused regulated +12 V | Fused regulated +12 V |
| MS1 and MS2 | Both to VIO | Both to VIO |
| SPREAD | GND | GND |
| Motor outputs M1A, M1B | First coil of motor 1 | First coil of motor 2 |
| Motor outputs M2A, M2B | Second coil of motor 1 | Second coil of motor 2 |

MS1 and MS2 high select 16 commanded microsteps per full step on this driver. Each motor needs its own driver. For the reference motor the coil pairs are black/green and red/blue. Verify each pair by continuity with the motor detached and all power off. Never plug or unplug the motor with a live driver. Do not bring 12 V to the ESP32 or its GPIO pins.

**RUN switch** • Tie both EN inputs together. Connect this shared line to ESP32 GPIO14 as an input, and pull it up to 3V3 through 2.2 kΩ. Connect one side of a normally open momentary button to the shared EN line and the other to GPIO27. The sketch pulls GPIO27 low only during a requested test. Releasing the button lets the pullup disable the drivers, even without another step command. Verify EN goes high on release with a meter before attaching the arms. With EN high the joints can coast. This bench interlock is not safety rated.

**Power** • Fit 100 µF low-ESR electrolytic capacitors rated at least 25 V close to each VM/GND pair, positive to VM. Use an enclosed listed 12 V DC adapter, low-voltage switch and fuse appropriate to your wiring. Keep the USB-powered ESP32 separate from the motor supply except for the common ground and 3.3 V driver logic. For these variable-VIO carriers, apply VM first, then USB to the ESP32. To shut down, release RUN, let everything stop, check EN is high, disconnect USB and then remove VM. Follow the [power sequencing notes](https://learn.watterott.com/silentstepstick/pinconfig/). Use the USB connection alone for flashing a completely detached controller.

**Current** • Check both driver current settings before running. On the specified adjustable Watterott TMC2209 only, the [manufacturer’s formula](https://learn.watterott.com/silentstepstick/faq/) is approximately 0.71 A RMS per volt of VREF. For the reference 0.40 A/phase motor, a conservative initial setting is 0.20 A RMS, about 0.28 V VREF or 0.28 A peak. Keep peak within the motor rating. Use the carrier vendor’s procedure and a meter. Never assume this voltage applies to another driver. Low current may not move the load reliably. Check for binding and excessive glide drag before changing current. Allow cooling and stop for abnormal heating.

## First motion

1. Use the Arduino IDE with Espressif’s ESP32 board support. Open the bench sketch in its matching folder, select the appropriate original ESP32 board and serial port, and upload on the detached controller. Disconnect power, then wire the system. Check [DevKitC GPIO labels](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html).
2. With the motor outputs disabled and arms free, set the starting pose viewed from above. Treat the center as the origin and right as +X. Point the first link right. Point the second link straight down the page, a clockwise quarter turn relative to the first. The tip is at (220, −220) mm. Use removable tape marks on the bench. Verify the cable can move through the test and keep fingers away. Leave out the magnet, ball and sand.
3. Switch on as above. In Serial Monitor use 115200 baud. Check that the motors remain idle. Sending a command with RUN open should produce no motion. If the motors start unexpectedly, stop and check EN wiring and the carrier selection.
4. Hold RUN and send only **a**. The first arm should move 4.5° counterclockwise and back. Release RUN and verify the marks. Reposition with the outputs disabled before each test. Repeat with **b** for the forearm, measuring its angle relative to the first arm. If the first motion is clockwise, change FLIP_A or FLIP_B in the sketch and reflash. If travel differs, check 1/16 mode, 1.8° motors, hub slip and lost steps.
5. Confirm during a dry jog that releasing RUN disables torque. Also test sending **x** to cancel. After a stop, manually reset the pose. Do not resume from a partial move.
6. With both jog directions verified, hold RUN and send **c** once. The tip should trace a 52 mm diameter circle centered at (194, −220) mm in about 13 seconds, then return and disable. Release RUN. Use the [motion preview](DD1-Motion.html) for a top view. It is a simulation only. If return marks disagree, stop and diagnose before adding any load.

The sketch limits each test to 80 shoulder and 144 elbow microsteps from its assumed starting position. Those are command limits, not physical limit switches. Do not start unless the marks align. The test cannot tell whether a joint missed a step. Keep this prototype supervised.
