# Quick Start

## The 30-second way: the on-screen readout

1. Open your Level Blueprint (or any actor that's in the level).
2. From **Event BeginPlay**, call **Show Perf OSD**. Leave its Settings at the defaults.
3. Press Play. The readout is in the top-left corner. **F10** hides it.

No Blueprint at all? Tick **Project Settings > Plugins > PerformanceViewer > Show OSD On Start** instead.
Everything it can do is on [On-Screen Readout](../panels/on-screen-readout.md).

## The 5-minute way: your own overlay widget

This builds a UMG overlay in your own style: FPS, thread times, memory and a live FPS graph.
Open `Demo/Examples/WBP_Example_Binding` (see [Demo project](../demo-project.md)) to see a finished one.

### 1. Make the Overlay Widget

Create a **Widget Blueprint** (Right-click > User Interface > Widget Blueprint). In the picker, choose
**PerfOverlayWidget** as the parent class.

Already have a widget? Open it and use **File > Reparent Blueprint > PerfOverlayWidget**.

![Creating the overlay widget](../media/quickstart-create-widget.gif)

### 2. Add Named TextBlocks

Drop a few **TextBlocks** into the widget and rename them exactly like this:

* `Text_FPS`
* `Text_FrameTime`
* `Text_Bottleneck`
* `Text_VRAM`
* `Text_RAM`

That's all the wiring there is. The names are how the plugin finds them. Any name you don't use is skipped.
The full list is on [Perf Overlay Widget](../panels/stock-overlay.md).

### 3. Add a Graph (Optional)

Search the Palette for **Perf Sparkline 01**, drop it in and rename it `Sparkline_FPS`.

### 4. Make a HUD

Create a **Blueprint Class** with **PerformanceViewerHUD** as its parent. Open it and set **Overlay Widget Class**
to the widget from step 1. Set **Target FPS** to the frame rate you're aiming for (default 60).

### 5. Use the HUD

Open your **GameMode** (or **World Settings > GameMode Override**) and set **HUD Class** to your new HUD.

### 6. Press Play

The overlay appears and fills itself in every frame.

![Overlay running](../media/quickstart-play.gif)

### No HUD? Use Update Stats

You don't have to use PerformanceViewerHUD. Add the widget with **Create Widget > Add to Viewport** as usual, and on its
**Event Tick** call **Get Subsystem (PerformanceViewerSubsystem) > Get Stats Collector > Update Stats**. The named
children fill in the same way. That's exactly what `WBP_Example_Binding` does.

Other ways that skip the overlay class:

* Bind a TextBlock to a stat in two clicks: [Bind Any Text to a Stat](../panels/bind-to-any-text.md)
* Update on a timer without Event Tick: [On Stats Updated](../panels/on-stats-updated.md)

## Next

* [Core Concepts](core-concepts.md) explains where the data comes from.
* [Graphics Settings Panel](../recipes/graphics-settings-panel.md) shows GPU and VRAM in an options menu.
