# Demo Project: the Stress Lab and the Examples

The plugin ships with a demo in its own Content folder, nothing to download. In the Content Browser, open **Settings > Show Plugin Content**, then **PerformanceViewer Content > Demo**.

| Map | What it is |
| --- | --- |
| `Maps/PVD_StressLab` | A dark lab room that loops through seven phases, each pushing one number on the readout. |
| `Maps/PVD_Examples` | The three ways to use the plugin, side by side, as small commented Blueprints to copy. |

Open a map and press **Play**.

<!-- video: PV_Demo_1 -->
<!-- /video -->

## The Stress Lab

![Calm phase](media/calm.jpg)

| # | Phase | What runs | What you'll see |
| --- | --- | --- | --- |
| 1 | CALM | nothing | the baseline, BOUND NONE |
| 2 | GPU LOAD | 24 shadowed lights and 24 layers of heavy translucent overdraw, ramping up | GPU time climbs, BOUND GPU |
| 3 | CPU LOAD | 1,200 Blueprint actors ticking every frame | game thread climbs, BOUND CPU |
| 4 | DRAW CALLS | 3,000 columns, each with its own material so nothing merges | thousands of draw calls |
| 5 | HITCHES | 1,200 actors spawned in one frame every 1.25 s | red columns in the frame graph, the hitch count |
| 6 | VRAM | ten 128 MB render targets, one at a time | VRAM climbs by 1.28 GB, then drops back |
| 7 | PAUSED | Set Game Paused | the readout keeps updating while the game is paused |

![GPU load](media/gpu-load.jpg)

![CPU load](media/cpu-load.jpg)

![Draw calls](media/draw-calls.jpg)

![VRAM](media/vram.jpg)

![Paused](media/paused.gif)

**Keys:** 1 to 7 jump to a phase, Space holds the cycle, Tab swaps Detailed and Compact, M walks over to the UMG screen, F10 hides the readout.

The readout is turned on by the map itself: `BP_PVD_Lab` calls **Show Perf OSD** on Begin Play. Open it to see how.

### The UMG screen

Press **M**. The monitor on the left shows `WBP_PVD_Wall`, a [Perf Overlay Widget](panels/stock-overlay.md) child: its texts, bars and sparklines are named the way the overlay fills them, so its whole graph is Tick → Get Stats Collector → **Update Stats**. The bar chart is a [Sparkline 02](panels/sparklines.md) fed from **On Thread Times Updated** with **Add Value**.

![The UMG screen](media/umg-screen.jpg)

### Make it lighter or heavier

The loads are variables on the `Lab_Director` actor in the level: `SwarmCount`, `BlockCount`, `BurstCount`, `MemBlocks`, and `MaxCost` on `Lab_GpuRig`. Turn them down for a phone or a slower PC.

The lab uses FXAA (it sets `r.AntiAliasingMethod` on Begin Play and puts your project's value back on End Play), so fast-moving numbers stay sharp.

## The Examples

`Demo/Examples`, all placed in `PVD_Examples`. Each is a few nodes with comments.

| Asset | Shows |
| --- | --- |
| `BP_Example_ShowOSD` | Begin Play → **Show Perf OSD** with a Settings variable. Change the layout, stats or corner in its Details panel. See [On-screen readout](panels/on-screen-readout.md). |
| `WBP_Example_Binding` | Parent class **Perf Overlay Widget**. Children named `Text_FPS_Value`, `Text_GPU_MS`, `Text_Bottleneck`, `Sparkline_FPS`... Tick → Get Subsystem → Get Stats Collector → **Update Stats** fills them all. See [Perf Overlay Widget](panels/stock-overlay.md). |
| `WBP_Example_TextNodes` | A plain User Widget. Tick → **Set Text** from **Get Text FPS**, **Get Text Frame Time**, **Get Text GPU** and **Get Text VRAM**. See [Bind any text](panels/bind-to-any-text.md). |
| `BP_Example_AddWidgets` | Create Widget + Add to Viewport for the two widgets. |

## Good to know

- The demo only uses engine content and the plugin. Nothing in it touches your project's `/Game` folder.
- Don't need it in your game? It's only cooked if a map you package uses it. You can also delete `Content/Demo` from your copy of the plugin.
