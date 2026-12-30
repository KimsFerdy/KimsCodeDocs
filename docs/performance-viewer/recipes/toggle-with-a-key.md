# Toggle the Overlay with a Key

**Press F1 to show or hide a PerformanceViewerHUD overlay.**

!!! tip "Using the on-screen readout?"
    It has its own key, **F10** by default, set by **Toggle Key** in its settings. It works while paused, with no input setup.
    To drive it from a menu instead, call **Toggle Perf OSD**. See [On-Screen Readout](../panels/on-screen-readout.md).

## Steps

In your **PlayerController** (or the Level Blueprint for a quick test):

1. Add an **F1** key event (or your own Input Action).
2. **Get HUD**, then **Cast To PerformanceViewerHUD** (or your Blueprint child of it).
3. From the cast, call **Toggle Overlay**.

There's also **Show Overlay**, **Hide Overlay** and **Is Overlay Visible** if you want to drive it from a menu
checkbox instead.

## Tips & Gotchas

* Hiding the overlay stops it updating, so a hidden overlay costs almost nothing. The stats are still collected
  underneath, so your other panels keep working.
* Want it hidden at startup? Call **Hide Overlay** on **Event BeginPlay** in your HUD Blueprint.
* If the cast fails, your GameMode's **HUD Class** isn't set to the PerformanceViewer HUD. See
  [Quick Start](../getting-started/quick-start.md), step 5.
