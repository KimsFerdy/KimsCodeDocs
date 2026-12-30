# PerformanceViewer 1.4

Live FPS, frame time, GPU, CPU, VRAM and memory stats for Unreal Engine 5. Put a ready-made readout on screen with one node, build your own UMG panel that fills itself in, or bind any text to any stat.

![The on-screen readout under GPU load](media/gpu-load.jpg)

<!-- video: PV_Intro_1 -->
<!-- /video -->

[Get it on Fab](https://www.fab.com/listings/6aeaa8ad-5f99-4d90-a322-60c39d6e49d5){ .md-button .md-button--primary } [Report a bug](https://github.com/KimsFerdy/KimsCodeDocs/issues){ .md-button }

## Four ways to show stats

| Way | Setup | Best for |
| --- | --- | --- |
| [On-screen readout](panels/on-screen-readout.md) | One node, **Show Perf OSD**, or a Project Settings tick box | A dev and QA readout, with a live frame-time graph, no widget to make |
| [Perf Overlay Widget](panels/stock-overlay.md) | Name your widgets `Text_FPS`, `Bar_VRAM`, `Sparkline_FPS`... | Your own styled HUD that fills itself in |
| [Bind any text](panels/bind-to-any-text.md) | Click **Bind**, pick a stat | A few values inside an existing menu |
| [On Stats Updated](panels/on-stats-updated.md) | Bind one event | Settings screens and your own logic, a few times per second |

All four read the same numbers, so they always agree. Mix them as you like.

## What it tells you

- **30+ stats every frame:** FPS, frame time, 1% low, game / render / RHI / GPU thread times, CPU usage, RAM, VRAM (your game's and system-wide on Windows), draw calls, primitives, hitches, GPU name, graphics API, battery and temperature.
- **Verdicts, not only numbers:** **Bottleneck** says CPU, GPU, balanced, or none when the frame has headroom. **FPS Health** compares FPS with your target. **Memory Pressure** warns before a phone runs out of memory.
- **Keeps working while the game is paused**, so pause menus and settings screens show live values.

## Pages

| | Page |
|---|---|
| Start | [Installation](getting-started/installation.md) · [Quick start](getting-started/quick-start.md) · [Core concepts](getting-started/core-concepts.md) |
| Show stats | [On-screen readout](panels/on-screen-readout.md) · [Perf Overlay Widget](panels/stock-overlay.md) · [Bind any text](panels/bind-to-any-text.md) · [On Stats Updated](panels/on-stats-updated.md) · [Sparklines](panels/sparklines.md) |
| Recipes | [Graphics settings panel](recipes/graphics-settings-panel.md) · [Toggle with a key](recipes/toggle-with-a-key.md) · [Low memory warning](recipes/low-memory-warning.md) |
| Reference | [Frame data](reference/frame-data.md) · [Blueprint library](reference/blueprint-library.md) · [Subsystem, HUD and collector](reference/subsystem-hud-collector.md) |
| Help | [Platform support](advanced/platform-support.md) · [Shipping builds](advanced/shipping-builds.md) · [Troubleshooting](advanced/troubleshooting.md) · [FAQ](advanced/faq.md) |
| | [Demo project: the Stress Lab and the examples](demo-project.md) · [Changelog](changelog.md) |

## Requirements

- Unreal Engine 5.4 to 5.9
- Develop on Windows, Linux or Mac; ship to Windows, Linux, Mac, Android and iOS
- Blueprint only is fine: everything is a Blueprint node, C++ gets the same functions

## Support

Bugs and questions: [open an issue](https://github.com/KimsFerdy/KimsCodeDocs/issues) and pick PerformanceViewer.
