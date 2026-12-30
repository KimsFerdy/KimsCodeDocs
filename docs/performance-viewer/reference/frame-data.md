# Frame Data (Every Stat)

`Perf Frame Data` is the struct holding one frame's worth of stats. **On Stats Updated**, **BP On Stats Updated** and
the collector's **Get Current Frame** all give you one. Break it to read any field.

Placeholder values (`0`, `-1`, `"Unknown"`) mean "not available here", never a real zero.

## Frame

| Field | Type | What it is |
| --- | --- | --- |
| `FPS` | Float | Smoothed FPS, so it doesn't flicker every frame. |
| `Frame Time MS` | Float | This frame's real time in milliseconds. Slow motion and time dilation don't change it. |

## Threads

| Field | Type | What it is |
| --- | --- | --- |
| `Game Thread Time MS` | Float | Gameplay/Blueprint work per frame, waits left out (the same number `stat unit` shows). |
| `Render Thread Time MS` | Float | Preparing draws per frame. `0` in Shipping without [the ini lines](../advanced/shipping-builds.md). With vsync on, it includes the wait for vsync, so it can read close to the whole frame. |
| `RHI Thread Time MS` | Float | Turning draw calls into graphics API commands. Draw-call heavy scenes show up here, not on the render thread. New in 1.4. |
| `GPU Time MS` | Float | GPU time per frame. `0` in Shipping without the ini lines. |

## RAM

| Field | Type | What it is |
| --- | --- | --- |
| `RAM Used MB` | Float | Physical memory your game uses. |
| `RAM Total MB` | Float | The device's physical memory. |
| `RAM Used Virtual MB` | Float | Virtual memory your game uses. |

## VRAM

| Field | Type | What it is |
| --- | --- | --- |
| `VRAM Used MB` | Float | Video memory **your game** uses. Mobile: texture pool used. |
| `VRAM Total MB` | Float | The card's dedicated memory. Mobile: texture pool size. |
| `VRAM Available MB` | Float | Room left in your game's budget. |
| `VRAM System Used MB` | Float | Every app on the card combined. Windows only. |
| `VRAM System Free MB` | Float | Total minus system used. Windows only. |
| `VRAM System Wide Available` | Boolean | True where the two fields above are real (Windows). Check it before showing them. |
| `VRAM Other Apps Used MB` | Float | System used minus your game. Windows only. |

## CPU

| Field | Type | What it is |
| --- | --- | --- |
| `CPU Core Count` | Integer | Physical cores. |
| `CPU Thread Count` | Integer | Logical cores, including hyperthreads. |
| `CPU Usage Percent` | Float | Your game's share of the whole CPU, 0-100. |
| `CPU Cores Used` | Float | The same thing in cores, e.g. `2.3` = about 2.3 cores busy. |

## Scene

| Field | Type | What it is |
| --- | --- | --- |
| `Draw Calls` | Integer | Draw calls last frame. `-1` where the engine doesn't count them. |
| `Primitives Drawn` | Integer | Triangles/primitives drawn last frame. Same note. |
| `Actor Count` | Integer | Actors in the world. |
| `Recent Hitch Count` | Integer | Hitches in the last **Hitch Window Seconds**. |

## Device

| Field | Type | What it is |
| --- | --- | --- |
| `GPU Name` | String | e.g. `NVIDIA GeForce RTX 4080`, `Adreno (TM) 740`. |
| `GPU Vendor` | String | `NVIDIA`, `AMD`, `Intel`, `Qualcomm`, `ARM`, `Apple`, `Imagination` or `Unknown`. |
| `Graphics API` | String | `DirectX 11`, `DirectX 12`, `Vulkan`, `OpenGL`, `Metal` or `Unknown`. |
| `Battery Level` | Integer | 0-100 on mobile. `-1` on desktop. |
| `Temperature Level` | Integer | Device heat level: `0` cool, `1`-`2` warm, `3` throttling, `4`-`6` worse. iOS, and Android on UE 5.8+. `-1` elsewhere. |

## Verdicts

| Field | Type | What it is |
| --- | --- | --- |
| `FPS Health` | Enum | `Good` at or above Target FPS, `Warning` at 50%+, `Critical` below 50%. |
| `Bottleneck` | Enum | `None`, `GPU`, `CPU` or `Balanced`, see below. |
| `Memory Pressure` | Enum | `Safe`, `Warning` above 65%, `Critical` above 85% of VRAM/texture pool used. |
| `Memory Pressure Ratio` | Float | The same as 0-1, ready for a progress bar. |

### How Bottleneck is decided

Checked in this order, every frame:

1. **None (headroom):** the frame is on target and the game, render, RHI and GPU times all stay under
   **Headroom Fraction** (80%) of the target frame time. Nothing is holding you back.
2. **GPU:** GPU time is more than 10% above the slowest CPU thread (game, render or RHI).
3. **CPU:** the slowest CPU thread is more than 10% above GPU time.
4. **Balanced:** they're within 10% of each other.

With vsync on, the engine counts the render and RHI threads' wait for vsync or the GPU as their own time. A thread
at **Wait Share** (80%) of the frame or more, while the frame is on target or the GPU also fills it, is treated as
waiting and left out. The stat values themselves aren't changed. Both settings are on the
[collector](subsystem-hud-collector.md#stats-collector).

## History

The collector keeps the last **History Size** values (default 80) of five stats, for graphs:
**Get FPS History**, **Get Frame Time History**, **Get GPU Time History**, **Get RAM History**, **Get VRAM History**.
Get the collector from **Get PerformanceViewerSubsystem > Get Stats Collector**.
