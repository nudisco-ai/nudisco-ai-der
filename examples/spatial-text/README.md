# nudisco ai — room to roam

Open `index.html` directly in a modern browser. This self-contained spatial-text playground uses original synthetic notes, inline CSS and JavaScript, system fonts and one canvas. It requests no network resources or persistent browser storage. Opening the HTML deliberately runs its script; loading the der plugin does not open it.

This example extends the [immersive-rendering skill](../../skills/nudisco-ai-immersive-rendering/SKILL.md). The existing [Room to arrive](../immersive-rendering/) example remains the smaller, fixed admission demonstration.

## Try it

1. With **Grab off**, select a note's text, follow its native **how it works** anchor, or open **read passage**. Closing the reading dialog restores the camera and requests focus on the opener. Navigation and physics pause while it is open.
2. Turn **Grab on** and drag a note. It can travel beyond its initial location without a return spring. A short throw has damped inertia. With reduced motion requested, dragging remains available and release has no inertia.
3. Pan away using empty-space dragging or the arrow buttons. Offscreen cards are unmounted. **Find moved note** deliberately returns the camera to the last moved note's current position. Its identity and displacement survive unmounting during this visit.
4. Zoom out with the wheel, buttons or a pinch on empty space. At less than 55% the canvas overview replaces DOM cards; detail returns at 65%. Both views use the same positions. Overview pauses physics and new admissions. Forced colors or an unavailable canvas keep the scene in detail at 65% or higher.
5. Press **queue a late note**. This manually simulates a response whose rectangle overlaps the current view. It stays unadmitted until its entire bounds are outside the protected viewport, including a 24-pixel margin. Pan away until the waiting count reaches zero, then return. Overview exit rechecks against the current camera, so it does not bypass the rule.

Keyboard alternatives: focus the scene and use arrows to pan; use the zoom buttons; focus a card with Grab on and use arrows to move it. Read buttons and links retain keyboard activation in Grab mode. A second pointer cancels a held throw and gives the camera the pinch gesture. Gesture cancellation, resize, visibility loss and a window blur clear motion rather than manufacturing a release velocity.

## Model and limits

The nine starting notes form an intentional initial scene; a tenth note is the only possible new admission. Known identities, current positions, mounted elements and camera coordinates are separate. Unmounting a card preserves its logical position. The finite list makes displaced-coordinate lookup a bounded scan, without a sector index or an eviction policy. A production archive needs its own bounded spatial index and explicit retention contract.

| Boundary | This example |
| --- | --- |
| Logical records | Nine initial notes and at most one late note |
| Mounted detail cards | At most ten; 350-pixel overscan and focused/held-card retention |
| Admission | Whole current rectangle outside a 24-pixel protected margin; deferred in overview |
| Physics | Nearby mounted cards only; 1/120-second substeps, at most eight per update |
| Throw | 460 world units/second cap; damping; at most 2.4 seconds of physics time before inertial rest |
| Coordinates | ±50,000 global numerical bound; no radius from each note's origin |
| Zoom | 25%–180%; overview/detail hysteresis at 55%/65% |
| Canvas | At most 1.5 million pixels; device pixel ratio capped at 1.5 |
| Persistence | In memory only; Reset and refresh discard positions |

The admission rule applies to genuinely new content. Remounting a known card is virtualization, not a new identity. Initial scene content and the explicit **Find moved note** action are intentional reveals. This finite example does not establish every-frame visual continuity during arbitrarily large camera jumps, native rendering performance, or the behavior of an unbounded archive.

Rectangle separation is approximate. Held or pinned cards can overlap; large jumps can tunnel past another card. Focus and text selection stop the relevant motion. The page does not implement general rigid-body geometry, continuous collision detection, attraction, a home tether, background drift, a network loader or permanent spatial memory.

## Inspect and test

`window.nudiscoSpatialDemo.snapshot()` returns detached copies of the finite state: camera, logical notes, mounted IDs, admission rectangles, reading/overview state and the logical-record limit. It does not expose a mutation interface. The scene element also exposes `data-mode`, `data-mounted` and `data-waiting` for inspection.

Run the model checks from the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_spatial_text.py' -v
```

The tests execute the actual inline model used by this page in Node through its explicit CommonJS test adapter. They cover displaced rediscovery, late admission and overview, current-camera bounds, collision/motion budgets, zoom anchoring, reading pause, reduced motion, hidden state, finite limits and detached snapshots. The harness also executes the page adapter with small DOM/event doubles to exercise pointer ownership, pinch cancellation, capture cleanup, the reader's focus request and canvas dimension limits. These checks do not establish native pointer, layout, text-selection, focus, keyboard, canvas rendering, accessibility or device behavior. Missing Node produces explicit skips. Record any actual browser checks separately in the repository validation record.

The scene and its synthetic prose are new der material under the MIT license. They do not export a world from the nudiscoverse, original manuscripts, character canon, private records or artwork.
