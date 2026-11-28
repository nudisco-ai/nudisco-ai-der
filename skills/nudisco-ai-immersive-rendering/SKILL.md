---
name: nudisco-ai-immersive-rendering
description: "Design and test immersive canvas or DOM worlds with offscreen admission, readable spatial text, displaced-object rediscovery and bounded nearby physics. Use when visual continuity, grab versus native reading, overview transitions, mobile gestures or memory matter. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.2.0"
  project: "nudisco ai der"
---

# nudisco ai — immersive rendering

An immersive space should retain breathing room and continuity. Optimize only a demonstrated problem and preserve the world's existing creative behavior.

## Identify the invariant

Define the visible viewport in world coordinates, its transform, and what counts as a newly admitted object. Separate an intentionally visible initial scene or explicit reveal from ordinary background spawning. For ordinary movement, the invariant is that a new object enters through an offscreen region rather than suddenly materializing inside the viewport. Use object bounds, not only object centers. Document margins, zoom levels and intentional exceptions.

## Test the existing implementation

Build a deterministic local fixture with mock content, fixed seeds and a reproducible camera path. Sample object identities and screen rectangles just before and after each update. Record transitions across zoom/overview thresholds, pan directions, viewport resize, delayed text responses, object displacement, cache eviction, and grab/drag input. Test touch and mouse separately. Report the sampling cadence: observed frames cannot prove all possible frames.

A useful assertion is: for each ordinary newly admitted object, its first measured rectangle must not intersect the protected viewport (including the chosen margin). An object already present before a camera move is not a new admission. Do not treat deliberate opening of a reader or initial scene as a spawn error.

Obtain reliable bounds before admission: reserve the actual displayed dimensions, or measure without visible paint using the intended width and font rules. Recheck the final geometry after text measurement, collision displacement and other same-update adjustments, before committing a newcomer's first visible paint. A check on estimated or earlier bounds cannot establish that final rectangle.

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

## Keep moved objects discoverable

Separate content identity, current world position, mounted DOM and camera state. Store displacement with the logical object; unmounting its element must not silently reset that position. When selecting nearby objects, query their current bounds, including displaced objects whose origin sector is outside the query. Deduplicate by stable identity before mounting.

Do not add a home-radius clamp or return-to-origin spring to repair a spatial-index defect. A global numerical coordinate bound, velocity limit and finite inertial duration solve different problems; document them separately. Keep the logical history and displaced-object search bounded. State what eviction means: remembering a moved object during this visit is not permanent retention across a refresh.

Treat admission and remounting as separate events. A known object returning to view retains identity; genuinely new late content must still pass the whole-object offscreen test against the current camera. Suppress new admissions during overview, then check again on detail return. A deliberate initial scene or user-requested jump can have an explicit reveal rule; never silently use that exception for ordinary navigation.

## Preserve reading and deliberate movement

Default to native links, text selection and reading. Make grab mode explicit. In grab mode, use pointer capture for drag/throw and suppress the pointer-generated click after movement; keep keyboard activation available. Convert pointer deltas through the current camera scale. Cancel a held body without imparting velocity on resize, visibility loss, pointer cancellation or entry of a second finger.

Use the world point beneath the two-finger midpoint as the zoom anchor. Rebase when the active pointer pair changes. Do not let a final single-finger event revive a cancelled throw. Provide keyboard controls and a way to read full content without precise dragging.

Pin focused, selected or deliberately read content as appropriate. An explicit reading view should pause navigation and physics, retain the camera, then clear its temporary content and restore focus to the opener or a surviving fallback. Do not remove the focused element merely because its original sector is offscreen.

## Bound the physical work

Advance only nearby, mounted bodies; sleep bodies after culling. Separate geometry reads, physics computation and DOM writes. Use fixed-size substeps with a maximum per update, capped velocity and damping. Account for the full displayed bounds when resolving collisions. Approximate rectangle separation is not a general rigid-body solver: pinned or dense objects can still overlap, and large moves can tunnel.

State the population bound as well as the substep bound. Pairwise collision work can grow quadratically with the active-body count. Use a declared finite population, an active-body cap or a pair/iteration budget with an explicit policy for unfinished work; proximity alone is not a hard work bound.

Pause physics in hidden tabs, overview and modal reading. Reduced motion should disable autonomous drift and inertial throws while retaining deliberate dragging, keyboard movement and appropriate separation. Stop requesting animation frames once nothing moves. A canvas overview can show current positions cheaply, but should not pretend to expose every DOM interaction.

## Exercise the boundaries

Test a moved object outside its origin sector, unmount it, revisit its displaced coordinates and verify identity and position. Test late content arriving inside the view, overview entry/exit, camera resize, focus retention, cancelled grabs, zoom anchoring, reduced motion and the documented cache limit. Measure the actual renderer rather than claiming frame-rate improvements from a separate model.

Optional repository examples demonstrate whole-object admission in `examples/immersive-rendering/` and finite spatial text in `examples/spatial-text/`. They use synthetic material and are not required to apply this workflow. Review their scope before adapting them; a finite scene does not establish unbounded-world performance.

## Deliverable

State the scene invariant, identity/position rules, retention and physics budgets, exact change scope, before/after measurements, geometry comparisons, desktop/mobile test cases and remaining device/browser gaps. Separate actual browser evidence from model tests. Do not add decorative controls or alter creative density just because a renderer can handle more objects.
