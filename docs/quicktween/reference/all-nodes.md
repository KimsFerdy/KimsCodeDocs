# All Nodes

Every QuickTween node. Right-click in any Blueprint graph and type the name, or browse the **QuickTween** category.

![Free](../docs-assets/badges/free.png){ height="22" } nodes are in the free **QuickTween Lite**. ![Pro](../docs-assets/badges/pro.png){ height="22" } nodes need **QuickTween**. The Control functions (Stop, Pause, Resume...) are in both.

| Node | Edition | Page | What it does |
| --- | --- | --- | --- |
| Tween Float To | ![Free](../docs-assets/badges/free.png){ height="22" } | [Values](../nodes/values.md) | Generic From/To float interpolation with the full Duration/Ease/Loop contract, no target required. |
| Tween Integer To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Same as Float To but stays a real integer the whole way through, not a float you round yourself. |
| Tween Vector To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Generic 3D vector interpolation, detached from any actor. |
| Tween Vector2D To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Generic 2D vector interpolation. |
| Tween Linear Color To | ![Free](../docs-assets/badges/free.png){ height="22" } | [Values](../nodes/values.md) | Generic color interpolation. |
| Tween Rotator To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Generic rotator interpolation, shortest-path. |
| Tween Transform To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Full loc/rot/scale blend in one call. |
| Tween Vector Bezier To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Value-tier cubic-Bezier curve between two Vectors via two control-point offsets - no target, just the raw curved value. |
| Tween Vector2D Bezier To | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Values](../nodes/values.md) | Same curve, 2D. |
| Tween Wave Float | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Mean-reverting random walk between a From/To range around a Base value, with a StabilityChance and an OnCrash event. |
| Tween Wave Integer | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same wander, integer output. |
| Tween Random Float | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Plain jittering value between From/To - no mean-reversion, no crash event, just noise. |
| Tween Random Integer | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same, integer. |
| Tween Flicker Float | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Discrete, dropout-capable multiplier flicker - random step intervals, occasional full dropouts to black, not a smooth curve. |
| Tween Flicker Integer | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same stutter, snapped to whole numbers. |
| Tween Flicker Vector | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Three fully independent flicker channels (X/Y/Z), each on its own random schedule. |
| Tween Flicker Vector2D | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same, two independent channels (X/Y). |
| Tween Flicker Color | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Four independent flicker channels (R/G/B/A). |
| Tween Actor Location | ![Free](../docs-assets/badges/free.png){ height="22" } | [Actors](../nodes/actors.md) | Moves an actor's world location over Duration with easing. |
| Tween Actor Rotation | ![Free](../docs-assets/badges/free.png){ height="22" } | [Actors](../nodes/actors.md) | Rotates an actor to a target FRotator. |
| Tween Actor Scale | ![Free](../docs-assets/badges/free.png){ height="22" } | [Actors](../nodes/actors.md) | Scales an actor to a target FVector scale. |
| Tween Actor Location & Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Actors](../nodes/actors.md) | Moves and rotates together in one call, output as a single Transform. |
| Tween Component Relative Location | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Components](../nodes/components.md) | Moves a scene component's relative location (relative to its parent) over Duration with easing, optional sweep. |
| Tween Component Relative Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Components](../nodes/components.md) | Rotates a scene component to a target relative FRotator, shortest-path. |
| Tween Component Relative Scale | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Components](../nodes/components.md) | Scales a scene component to a target relative FVector scale. |
| Tween Component Relative Location & Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Components](../nodes/components.md) |  |
| Tween Widget Position | ![Free](../docs-assets/badges/free.png){ height="22" } | [Widgets](../nodes/widgets.md) | Moves a UMG widget's render translation. |
| Tween Widget Rotation | ![Free](../docs-assets/badges/free.png){ height="22" } | [Widgets](../nodes/widgets.md) | Rotates a widget's render angle. |
| Tween Widget Scale | ![Free](../docs-assets/badges/free.png){ height="22" } | [Widgets](../nodes/widgets.md) | Scales a widget's render scale. |
| Tween Widget Opacity | ![Free](../docs-assets/badges/free.png){ height="22" } | [Widgets](../nodes/widgets.md) | Fades a widget's render opacity. |
| Tween Actor Location (Bezier) | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Cubic-Bezier curved move via two control-point offsets, with optional bLookAtDirection to face the direction of travel. |
| Tween Component Relative Location (Bezier) | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Tween Widget Position (Bezier) | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Same curve, 2D, for UMG. |
| Tween Follow Spline Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Moves an actor along a USplineComponent between a StartDistance and EndDistance (EndDistance = -1 means "ride the whole spline"), with optional bOrientToSpline to face travel direction. |
| Tween Follow Spline Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Tween Orbit Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Circles an actor around a pivot point - or a live PivotActor that keeps updating - with adjustable radius-in/radius-out, arc angle, axis, and an optional Wobble for a non-perfect-circle orbit. |
| Tween Orbit Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Tween Orbit Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Same orbital math, for UMG. |
| Tween Orbit Vector | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Same math, pure value output - with an explicit StartAngleDegrees pin since there's no actor position to derive a start angle from. |
| Tween Spiral To Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Corkscrews from the actor's current position to a destination - or a live ToActor - with a decaying radius on its own separate RadiusEase, so the spiral visibly tightens as it lands. |
| Tween Spiral To Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Tween Magnet Pull Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Moves toward a destination while getting pulled sideways toward a separate AttractorLocation - or a live AttractorActor - with distance-decaying pull via FalloffSharpness and Damping. |
| Tween Magnet Pull Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Tween Magnet Pull Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Same magnetic-curve math, for UMG. |
| Tween Ricochet Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) | Bounces an actor off a plane BounceCount times with decaying BounceHeight via Restitution, plus an optional bSpinOnBounce kick and a per-bounce OnBounce event. |
| Tween Ricochet Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Paths](../nodes/paths.md) |  |
| Shake Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Positional shake - FVector Amplitude + Frequency, decaying over Duration via the ease. |
| Shake Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Positional shake for a UMG widget. |
| Shake Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Positional shake for a scene component - FVector Amplitude + Frequency, decaying over Duration via the ease. |
| Shake Actor Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Angular shake - FRotator amplitude, same decay model as Shake Actor. |
| Shake Widget Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Angular shake for a widget. |
| Shake Component Rotation | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) |  |
| Punch Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Elastic offset-and-return via EaseOutElastic - the classic "punch" effect. |
| Punch Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Same, for widgets. |
| Punch Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Elastic offset-and-return via EaseOutElastic on a scene component - the classic "punch" effect, component-scoped. |
| Pop Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Scales up then back down through a peak multiplier - a snappy uniform pop. |
| Pop Widget | ![Free](../docs-assets/badges/free.png){ height="22" } | [Effects](../nodes/effects.md) | Same, for widgets. |
| Pop Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) |  |
| Pulse Actor | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Looping gentle scale oscillation. |
| Pulse Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) | Same, for widgets. |
| Pulse Component | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Effects](../nodes/effects.md) |  |
| Typewriter Text | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Text & Card Effects](../nodes/ui-effects.md) | Reveals FText character by character at a CharsPerSecond rate, with an OnCharacter event per letter. |
| Counter | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Text & Card Effects](../nodes/ui-effects.md) | Animates a TextBlock's displayed integer from From to To with optional Prefix/Suffix. |
| Card Flip Widget | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Text & Card Effects](../nodes/ui-effects.md) | Flips a widget around its horizontal or vertical axis via RenderScale, with an OnMidpoint event to swap content and an optional MinScaleAtMidpoint for a full edge-on flatten. |
| Tween Material Scalar Parameter | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Materials](../nodes/materials.md) | Tweens a named scalar parameter on a UMaterialInstanceDynamic. |
| Tween Material Vector Parameter | ![Pro](../docs-assets/badges/pro.png){ height="22" } | [Materials](../nodes/materials.md) | Same, for an FLinearColor parameter. |
