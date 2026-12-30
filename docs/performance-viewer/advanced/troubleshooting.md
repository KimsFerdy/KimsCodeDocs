# Troubleshooting

## The on-screen readout doesn't show

* With **Show OSD On Start**: it only runs in game worlds (Play, Standalone, packaged), and skips Shipping unless **Show OSD In Shipping** is ticked.
* With **Show Perf OSD**: make sure the node actually runs, for example from Begin Play of an actor that's in the level.
* You pressed **F10** by accident. Press it again.

## BOUND reads CPU or the render thread is the whole frame

With vsync on, the render thread's wait for vsync is counted as its time (`stat unit` shows it too). 1.4 leaves that wait out of BOUND, so update to 1.4. If a real render-thread load still reads wrong, lower **Wait Share** on the collector.

## The overlay doesn't appear

* Check your GameMode's **HUD Class** is your PerformanceViewerHUD (or the World Settings override in this level).
* Check **Overlay Widget Class** is set on the HUD. The Output Log says
  `PerformanceViewerHUD: No OverlayWidgetClass set` when it's empty.
* Check the widget's parent is **PerfOverlayWidget**. If it isn't, the log says `CreateWidget returned null`.

## A TextBlock stays empty

The name doesn't match. It must be exact, e.g. `Text_FPS`, not `Text_Fps` or `FPS_Text`. Compare it with the
[name tables](../panels/stock-overlay.md#widget-names).

## Render thread and GPU show N/A

You're in a Shipping build. Add the [two ini lines](shipping-builds.md).

## VRAM System / Other Apps show N/A

Those only exist on Windows. Check **Is VRAM System Wide Available** before showing them.

## Battery or temperature show N/A

Expected on desktop. Battery works on Android and iOS. Temperature works on iOS, and on Android from UE 5.8.

## Values freeze when the game is paused

Update to **1.3.1** or later. Earlier versions stopped measuring while paused.

## Draw calls show N/A

The engine doesn't count draw calls in that build. It's normal in Shipping.

## The FPS sparkline is red when FPS is good

Sparkline 01 turns red when the newest value is near the **top** of its range. That suits frame time, where high
is bad, but not FPS. Tick **Higher Is Better** on it (1.4). The overlay's `Sparkline_FPS` does this for you.
