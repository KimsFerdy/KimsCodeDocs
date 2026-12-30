# FAQ

**What's the quickest way to see my stats?**
Call **Show Perf OSD** on Begin Play, or tick **Show OSD On Start** in Project Settings. See [On-Screen Readout](../panels/on-screen-readout.md).

**Is there an example project?**
Yes, inside the plugin: the Stress Lab and three how-to examples. See [Demo project](../demo-project.md).

**Why does BOUND say NONE?**
Your frame is on target with room to spare, so nothing is limiting it. That's the good result.

**Does it cost performance?**
Very little. The stats are read once per frame from values the engine already tracks. System-wide VRAM on
Windows and memory on Android are polled once per second, not every frame.

**Do I have to use PerformanceViewerHUD?**
No. It's only for the stock overlay. Binds and On Stats Updated work in any widget with any HUD.

**Can I use it in my game's settings menu?**
Yes, that's a common use. See [Graphics Settings Panel](../recipes/graphics-settings-panel.md).

**Does it work while the game is paused?**
Yes, from 1.3.1. The on-screen readout and its F10 key work while paused too.

**Which engine versions?**
Unreal Engine 5.4 to 5.9, from 1.4.

**Is my game's VRAM or the whole card's VRAM shown?**
**VRAM Used** is your game only. **VRAM System Used** is every app combined (Windows only).

**Why does mobile show a texture pool instead of VRAM?**
Phones don't report video memory separately. The texture pool is the budget Unreal actually manages there.

**Can I read stats from C++?**
Yes. Use `UPerformanceViewerBlueprintLibrary`, or get `UPerformanceViewerSubsystem` from the world. See
[Subsystem, HUD & Collector](../reference/subsystem-hud-collector.md).

**Does it work in multiplayer / split screen?**
Stats are per world, so every local player reads the same numbers. Each player can have their own widget.
