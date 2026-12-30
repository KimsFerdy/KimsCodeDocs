# Core Concepts

## Where the Stats Come From

Every world gets one **PerformanceViewer Subsystem**. It's created automatically and measures everything once per
frame, whether or not anything is showing the numbers. You never spawn it.

```text
PerformanceViewer Subsystem   (one per world, runs every frame, even while paused)
        |
        +-- Stats Collector   measures everything into one Frame Data struct
                |
                +-- On-screen readout     -> Show Perf OSD, drawn in Slate, no widget
                +-- Perf Overlay Widget   -> your UMG overlay (HUD or Update Stats)
                +-- Blueprint Library     -> any TextBlock / ProgressBar bind
                +-- On Stats Updated      -> any widget, a few times per second
```

All four ways at the bottom read the **same** numbers, so the readout and your own panel always agree.

## Four Ways to Show Stats

| Way | Best for | Needs PerformanceViewerHUD? |
| --- | --- | --- |
| [On-screen readout](../panels/on-screen-readout.md) | A dev/test readout in one node | No |
| [Perf Overlay Widget](../panels/stock-overlay.md) | Your own styled HUD that fills itself in | No (the HUD or one Update Stats call) |
| [Bind to a stat](../panels/bind-to-any-text.md) | A few values in your own UI | No |
| [On Stats Updated](../panels/on-stats-updated.md) | Settings screens, custom logic, cheaper updates | No |

You can mix them. For example, keep the readout for testing and bind your settings menu to the library.

## Target FPS

**Target FPS** (default 60) is the frame rate you're aiming for. Three things use it:

* **FPS Health**: Good at or above target, Warning at 50% or more, Critical below 50%.
* **Hitches**: a frame counts as a hitch when it takes longer than `(1000 / Target FPS) x Hitch Multiplier` ms.
* **Bottleneck**: `None` when the frame is on target with headroom.
* The threshold line on the FPS and frame time sparklines, and the target line in the readout's graph.

Set it on PerformanceViewerHUD, or on the subsystem if you don't use the HUD.

## What "N/A" Means

When a stat can't be read on the current platform or build, it holds a placeholder (`0`, `-1` or `"Unknown"`) and the
text shows **N/A**. It never shows a fake zero. Battery on a desktop PC is the common example.
[Platform Support](../advanced/platform-support.md) lists what each platform has.

## Pausing

Stats keep updating while the game is paused with **Set Game Paused**, so pause menus and options screens show live
values. (This needs version 1.3.1 or later.)
