# On-Screen Readout

**One node, a full perf readout. No widget to make, no HUD to set.** New in 1.4.

![Detailed layout](../media/osd-detailed.jpg){ width="280" }

The readout is drawn straight in Slate, so it costs almost nothing, never blocks clicks, sits above every UMG widget and keeps updating while the game is paused.

<!-- video: PV_OSD_1 -->
<!-- /video -->

## Show it

Pick one:

- **Blueprint:** call **Show Perf OSD** anywhere, for example on Begin Play. Make its **Settings** pin a variable so you can change it in the Details panel.
- **No Blueprint at all:** **Project Settings > Plugins > PerformanceViewer**, tick **Show OSD On Start**. It comes up in every game world.

Press **F10** to hide it and bring it back. The key works while paused and needs no input setup.

| Node | What it does |
| --- | --- |
| `Show Perf OSD (Settings)` | Puts the readout on screen. Call it again to change its settings live. |
| `Hide Perf OSD` | Takes it off. Its settings are kept. |
| `Toggle Perf OSD` | Hides it, or brings it back with its last settings (or the Project Settings ones). |
| `Is Perf OSD Visible` | True while it's showing. |

The same four live on the **PerformanceViewer Subsystem** (`Show OSD`, `Hide OSD`, `Toggle OSD`, `Is OSD Visible`), plus `Get OSD Settings`.

## Two layouts

| Detailed | Compact |
| --- | --- |
| One stat per row, the GPU name and graphics API on top, the frame graph at the bottom. | One line across the top of the screen, graph at the end. Good for videos and phones. |

![Compact layout](../media/osd-compact.jpg)

## The frame graph

Every frame is drawn, by time, so a hitch shows as a **red column** at the moment it happened. The line is your target frame time (60 fps by default). **Graph Seconds** sets how far back it goes, and **1% Low** is measured over the same window.

![Hitches in the frame graph](../media/hitches.gif)

## Settings

`Perf OSD Settings`, on the node and in Project Settings:

| Setting | Default | What it does |
| --- | --- | --- |
| `Layout` | Detailed | Detailed (one row per stat) or Compact (one line). |
| `Stats` | empty | Which stats, in order. Empty = FPS, Frame, 1% Low, GPU, Game, Render, CPU, VRAM, RAM, Hitch, Bound. |
| `Show Header` | on | GPU name and graphics API on top (Detailed only). |
| `Show Frame Graph` | on | The live frame-time graph. |
| `Graph Seconds` | 5 | How many seconds the graph and 1% Low cover (1 to 30). |
| `Corner` | Top Left | Top Left, Top Right, Bottom Left or Bottom Right. |
| `Margin` | 20, 20 | Distance from the screen edges. |
| `Scale` | 1 | Size (0.5 to 4). Use 1.5 to 2 on a 4K screen or a phone. |
| `Text Refresh Rate` | 4 | How many times per second the numbers change. Each number is the average over that time, so it stays readable. The graph moves every frame. |
| `Toggle Key` | F10 | Hides and shows it. Set to None to turn the key off. |
| `Colors` | | One accent per group (frame, GPU, CPU, memory), plus good / warning / critical and the background. |

Stats you can add: FPS, Frame Time, 1% Low FPS, Game Thread, Render Thread, GPU Time, CPU Usage, RAM, VRAM, Draw Calls, Primitives, Hitches, Bottleneck, Battery.

## Reading it

- **Colors on FPS, Frame and 1% Low:** green is on target, yellow is slower than target, red is less than half of it. **HITCH** turns red when there was one in the window.
- **BOUND:** `GPU`, `CPU`, `EVEN` (both about the same), or `NONE` when the frame is on target with room to spare. It shows the most common verdict over each refresh, so it doesn't flicker. See [Bottleneck](../reference/frame-data.md#verdicts) for the rules.
- **RENDER near the whole frame with vsync on is normal.** The engine counts the render thread's wait for vsync as its time (`stat unit` shows the same). PerformanceViewer knows this and leaves the wait out of BOUND.
- **Bars:** CPU, RAM, VRAM and battery get a small bar under the number. The VRAM bar turns yellow, then red, with [memory pressure](../reference/frame-data.md#verdicts).

## Tips and gotchas

- **Shipping:** Show OSD On Start skips Shipping builds unless you also tick **Show OSD In Shipping**. Show Perf OSD from Blueprint works in every build.
- In Shipping, render and GPU times need [two ini lines](../advanced/shipping-builds.md).
- The F10 key starts listening the first time the readout is shown, so a Blueprint that never shows it doesn't steal the key.
- The font is the engine's monospace Slate font, so numbers don't jump sideways. It's packaged with every game, no setup.
