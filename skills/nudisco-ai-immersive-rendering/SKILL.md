---
name: nudisco-ai-immersive-rendering
description: "Design regression tests and targeted optimizations for immersive scrolling, zooming, canvas or DOM worlds. Use when offscreen spawning, visual continuity, mobile gestures, memory or layout performance matter. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — immersive rendering

An immersive space should retain breathing room and continuity. Optimize only a demonstrated problem and preserve the world's existing creative behavior.

## Identify the invariant

Define the visible viewport in world coordinates, its transform, and what counts as a newly admitted object. Separate an intentionally visible initial scene or explicit reveal from ordinary background spawning. For ordinary movement, the invariant is that a new object enters through an offscreen region rather than suddenly materializing inside the viewport. Use object bounds, not only object centers. Document margins, zoom levels and intentional exceptions.

## Test the existing implementation

Build a deterministic local fixture with mock content, fixed seeds and a reproducible camera path. Sample object identities and screen rectangles just before and after each update. Record transitions across zoom/overview thresholds, pan directions, viewport resize, delayed text responses, object displacement, cache eviction, and grab/drag input. Test touch and mouse separately. Report the sampling cadence: observed frames cannot prove all possible frames.

A useful assertion is: for each ordinary newly admitted object, its first measured rectangle must not intersect the protected viewport (including the chosen margin). An object already present before a camera move is not a new admission. Do not treat deliberate opening of a reader or initial scene as a spawn error.

## Optimize without altering visuals

1. Measure actual hot paths first (layout reads, style/layout recalculation, DOM count, paint or scripting duration). A frame-rate estimate from an unrelated microbenchmark is not evidence.
2. Separate geometry reads from DOM writes. Batch layout-dependent reads, then compute decisions, then commit writes together when ordering permits. Verify that the same objects and positions are produced before and after.
3. Keep temporary scene caches bounded. Preserve recent deterministic content where useful; define what eviction means for return visits. Do not introduce persistent visitor storage or a new render loop to solve a local performance issue.
4. Avoid background work while hidden, and prefer event-driven redraws for static views. Respect existing motion controls and accessibility.
5. For two-finger navigation, keep the world point under the gesture midpoint stable through scale changes; use existing zoom bounds. Cancel conflicting drag/grab state without imparting accidental velocity. Check touch cancel, second-finger entry, and transition back to single-finger input.

## Example assertion (pseudocode)

```
for object in after_scene - before_scene:
    if object.kind == ordinary_admission:
        assert not intersects(object.screen_bounds, protected_viewport)
```

If delayed data returns for a region now on screen, queue admission rather than moving the objects to artificial positions. Test with a delayed response and a camera move during the delay.

## Deliverable

State the scene invariant, exact scope, before/after measurements, geometry comparisons, desktop/mobile test cases, and remaining device/browser gaps. Do not add decorative controls or alter creative density just because a renderer can handle more objects.
