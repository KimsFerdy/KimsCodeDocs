# Demo: the Tween Museum

**A walkable level with a station for every kind of tween. Open any station and copy what it does.**

![Demo: the Tween Museum](docs-assets/museum.png)

The museum ships inside the plugin, so there is nothing extra to download. Every station is one small Blueprint, laid out like documentation: one comment box per idea, pins at their defaults except the ones the station is about.

## Open It

1. In the Content Browser, open **Settings** and tick **Show Plugin Content**.
2. Open `QuickTween Content/Demo/Maps/QTD_Museum`.
3. Press **Play**.

## Getting Around

* **WASD + mouse** to fly.
* **1-9** glide to a wing, **0** back to the start. The glide is itself a QuickTween (Tween Actor Location + Tween Rotator To).
* **T** starts the tour, which glides through every wing. It also starts after 90 s without a key.
* Step on the blue pad in front of a station to replay it.

## The Wings

| Key | Wing | What it shows |
| --- | --- | --- |
| 1 | Ease Hall | 32 lanes racing every ease side by side, plus a custom curve |
| 2 | Values | Float, Integer, Vector, Color, Rotator, Transform, Vector Bezier |
| 3 | Wave & Flicker | A price chart, dice, flickering lights and neon |
| 4 | Actor & Component | Doors, a robot arm, a drone, a hopping gift, a turret |
| 5 | Paths | Orbit, spiral, magnet pull, ricochet, spline |
| 6 | Effects | Shake, Punch, Pop, Pulse, and Single Capture on and off |
| 7 | UI Theater | Nine screens: menus, cards, coins, toasts, typewriter text |
| 8 | Material | Dissolve, hit flash, glow, charge, shield, neon |
| 9 | Finale | One chain that fires every family in a row |

## Good to Know

* The demo uses only engine shapes and its own materials, nothing from your project.
* Nothing in the plugin uses it. Delete the `Demo` folder any time.
* Lite has no demo, since the stations use full QuickTween nodes.
