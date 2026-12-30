# Subsystem, HUD & Collector

## PerformanceViewer Subsystem

`UPerformanceViewerSubsystem`. One per world, created automatically, measures every frame (paused or not). Get it
with the **Get PerformanceViewerSubsystem** node.

| Property | Default | What it does |
| --- | --- | --- |
| `Target FPS` | `60` | Frame rate you're aiming for (1-360). Drives FPS Health and hitches. PerformanceViewerHUD overwrites this with its own Target FPS. |
| `Data Capture Rate` | `10` | How many times per second **On Stats Updated** fires (1-120). Doesn't change how often stats are measured. |

| Function / Event | What it does |
| --- | --- |
| `Get Stats Collector` | Returns the collector, for history arrays and settings. |
| `On Stats Updated (Frame)` | Fires Data Capture Rate times per second. See [On Stats Updated](../panels/on-stats-updated.md). |
| `Show OSD (Settings)` / `Hide OSD` / `Toggle OSD` | The [on-screen readout](../panels/on-screen-readout.md), same as the library's Show / Hide / Toggle Perf OSD. |
| `Is OSD Visible` / `Get OSD Settings` | Whether it's up, and the settings it uses. |

```cpp
#include "PerformanceViewerSubsystem.h"

if (UPerformanceViewerSubsystem* PV = GetWorld()->GetSubsystem<UPerformanceViewerSubsystem>())
{
    const FPerfFrameData& Frame = PV->GetStatsCollector()->GetCurrentFrame();
}
```

## PerformanceViewerHUD

`APerformanceViewerHUD`. Creates your overlay widget and updates it every frame, including while paused. Optional:
only needed for the [stock overlay](../panels/stock-overlay.md).

| Property | Default | What it does |
| --- | --- | --- |
| `Overlay Widget Class` | none | Your Widget Blueprint (parent: PerfOverlayWidget). |
| `Target FPS` | `60` | Copied to the subsystem every frame. |

| Function | What it does |
| --- | --- |
| `Show Overlay` / `Hide Overlay` / `Toggle Overlay` | Shows or hides the overlay. Hidden overlays don't update. |
| `Is Overlay Visible` | True when it's showing. |
| `Get Stats Collector` | Same collector the subsystem owns. |

## Project Settings

**Project Settings > Plugins > PerformanceViewer**, saved in `DefaultGame.ini`.

| Setting | Default | What it does |
| --- | --- | --- |
| `Show OSD On Start` | off | Shows the [on-screen readout](../panels/on-screen-readout.md) in every game world as soon as play begins. |
| `Show OSD In Shipping` | off | Lets Show OSD On Start work in Shipping builds too. |
| `OSD` | | The readout settings Show OSD On Start uses, and Toggle uses before anything else set them. |

## Stats Collector

`UPerfStatsCollector`. Does the measuring. The subsystem owns it, so you don't create one yourself.

| Property | Default | What it does |
| --- | --- | --- |
| `History Size` | `80` | How many values each history array keeps (10-500). |
| `Hitch Multiplier` | `2` | A frame is a hitch when it's this many times longer than a Target FPS frame (1.1-10). |
| `Hitch Window Seconds` | `5` | How far back **Recent Hitch Count** looks (1-60). |
| `Headroom Fraction` | `0.8` | Bottleneck reads **None** when the frame is on target and every thread and the GPU stay under this share of it (0.1-1). |
| `Wait Share` | `0.8` | A render or RHI thread at this share of the frame or more is treated as waiting for vsync or the GPU and left out of Bottleneck (0.5-1). Keep it at or below Headroom Fraction. See [How Bottleneck is decided](frame-data.md#how-bottleneck-is-decided). |
| `Target FPS` | `60` | Copied from the subsystem every frame. |

| Function | Returns |
| --- | --- |
| `Get Current Frame` | The latest [Frame Data](frame-data.md). |
| `Get FPS History` / `Get Frame Time History` / `Get GPU Time History` / `Get RAM History` / `Get VRAM History` | Arrays of the last History Size values, oldest first. |
