# Changelog

## 1.4

* The Tween Museum: a walkable demo level inside the plugin, 9 wings and 50+ stations. See [Demo: the Tween Museum](../demo-project.md).
* Unreal Engine 5.4 and up. 5.2 and 5.3 stay on 1.2.
* Fix: Tween Spiral To Actor and Component now start exactly where the target is, instead of jumping sideways by Radius on the first frame.
* Fix: Orbit nodes with Wobble loop without a jump, and land on Radius To.
* Fix: tweens started from the same On Complete (or any other tween event) now start on the same frame.

## 1.3

* Single Capture is on by default for Shake, Punch, Pop and Pulse, so retriggering an effect never drifts the target.
* Card Flip Widget and both Ricochet nodes support Single Capture.

## 1.2

* Component nodes: relative location, rotation, scale and location + rotation, plus Shake Component and Punch Component.
* Path nodes: Bezier arcs, Follow Spline, Orbit, Spiral, Magnet Pull and Ricochet.
* Bezier value nodes (Vector and Vector 2D).
* Flicker nodes: Float, Integer, Vector, Vector 2D and Color.
* Rotation shakes for actors, widgets and components.
* Card Flip Widget.
* Stop All Tweens.
