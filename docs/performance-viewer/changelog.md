# Changelog

## 1.4

* **New:** [On-screen readout](panels/on-screen-readout.md). One node, **Show Perf OSD**, or a Project Settings tick
  box. Detailed or Compact layout, pick the stats, the corner, the size and the colors, a live frame-time graph with
  hitches in red, a 1% low, F10 to hide it (works paused, no input setup). Drawn in Slate, so no widget to make.
* **New:** [Demo project](demo-project.md) inside the plugin: the Stress Lab (seven phases, each pushing one number:
  GPU, CPU, draw calls, hitches, VRAM, paused) and three how-to examples (Show Perf OSD, Perf Overlay Widget with
  Update Stats, Get Text nodes in a plain widget).
* **New:** Bottleneck value **None (headroom)**: the frame is on target with room to spare. New collector setting
  **Headroom Fraction**.
* **New:** `RHI Thread Time MS` in the frame data. Draw-call heavy scenes now count as CPU load.
* **New:** Sparkline 01 **Higher Is Better**, for FPS. The overlay's `Sparkline_FPS` turns it on, so good FPS is green.
* **Fix:** Bottleneck read CPU on a calm vsync'd frame, in standalone and packaged games. The game thread now leaves
  the vsync wait out (the same number as `stat unit`), and a render or RHI thread waiting for vsync or the GPU is left
  out of the verdict (new collector setting **Wait Share**).
* **Fix:** Temperature Level always read `-1`. It's now the device heat level (0 cool to 6), on iOS, and on Android from UE 5.8.
* **Fix:** FPS and frame time use the real frame time, so slow motion and time dilation no longer skew them.
* **Fix:** the overlay's FPS and frame time sparklines never drew their target line.
* **Fix:** Sparkline 02 drew Bar style as a line, and the Tiled Image grid as a solid box.
* **Engines:** 5.4 to 5.9.

## 1.3.1

* **Fix:** Stats keep updating while the game is paused with Set Game Paused, both in the stock overlay and in
  custom panels. Before this, pause menus and settings screens showed frozen VRAM, RAM and FPS values.

## 1.3

* **New:** PerformanceViewer Subsystem. Stats are collected per world automatically, so any widget can read them
  without PerformanceViewerHUD.
* **New:** Blueprint Library with 72 bindable nodes (40 Text, 32 Raw).
* **New:** On Stats Updated event, firing a few times per second, as an alternative to Event Tick.
* **New:** VRAM on Linux through Vulkan.
* **New:** System-wide and "other apps" VRAM on Windows.
* **New:** CPU core count, thread count, usage % and cores used.
* **New:** Perf Sparkline 02 (line or bar chart with optional grid).
* **New:** Get Health Label helper.
* **Breaking:** Perf Sparkline was renamed Perf Sparkline 01. Sparklines placed in older widgets need to be placed again.

## 1.2

* **New:** Primitives drawn, actor count and hitch count, with `Text_Primitives`, `Text_ActorCount` and `Text_Hitches`.
* **New:** Hitch Multiplier and Hitch Window Seconds settings.

## 1.1

* **New:** VRAM available, GPU name and vendor, Memory Pressure, VRAM sparkline, split number-only text slots,
  `Bar_MemoryPressure`.
* **Fix:** Android packaging error, more reliable VRAM reading, real RAM total on the RAM bar, bottleneck no longer
  flickers between CPU and GPU.

## 1.0

* First release: FPS, frame time, thread times, RAM, VRAM, draw calls, graphics API, battery, temperature, sparklines.
