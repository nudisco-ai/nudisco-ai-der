# nudisco ai — room to arrive

A small, synthetic demonstration of the [immersive-rendering skill](../../skills/nudisco-ai-immersive-rendering/SKILL.md). Open `index.html` directly in a modern browser. No server, build step, account or network connection is required. This example is optional repository material; loading the plugin does not open or execute it.

## Presentation

The decorative treatment uses inky violet surfaces, lavender headings, mint admission markers and warm amber warning markers. A small four-point star links it visually to the offline publishing starter. The star, gradient and shadows are local CSS; the scene's paint uses CSS variables. Labels, dashed outlines and the existing narration continue to explain the states alongside color.

This styling is scoped to the der examples. It changes no scene coordinates, timings, controls or JavaScript. Print rules switch to light surfaces and dark text. Source checks and remaining native browser limits are recorded in [validation](../../docs/validation.md).

## Try it

1. Leave **Whole object** selected and press **Next step**. The first candidate's rectangle overlaps the protected margin, although its center is outside. It stays queued.
2. Step again. The camera moves left; the candidate is completely outside the protected area and can join the scene.
3. Continue through the delayed-response case. The camera reaches the requested region before the simulated response arrives, so the response is checked against the current view and queued until the camera moves away.
4. Select **Center only** to restart with an intentionally inadequate rule. Its first admission records one overlap.
5. Open and close the sample note, including with Escape, to check focus restoration.

The dashed queued outlines are explanatory markers. They are not admitted content. The two initial objects are intentional initial-scene content, so they are not treated as background admissions.

## Fixed sequence

The visible viewport is `(300, 95, 360, 260)` in logical screen units. Its 20-unit protected margin produces `(280, 75, 400, 300)`. Rectangles use `(x, y, width, height)`. An edge merely touching the protected boundary does not overlap it.

| Step index | Camera x | Event | Whole-object outcome |
| --- | ---: | --- | --- |
| 0 | 0 | Two initial objects | No admission check |
| 1 | 0 | Edge candidate arrives at world x 352, width 112 | Queued; center-only instead records an overlap |
| 2 | -140 | Camera moves left | Edge candidate admitted outside the protected area |
| 3 | 0 | Camera returns; late request begins | Existing edge object retains its identity |
| 4 | 450 | Simulated late response arrives at world x 600 | Queued against the current view |
| 5 | 850 | Camera moves beyond the late object | Late object admitted outside the protected area |
| 6 | 450 | Camera returns | Existing late object enters view; no new admission |

The scene retains at most four objects and the queue accepts at most two. This finite fixture admits only two new objects, so its admission history is also bounded. Reset discards that in-memory state. There are no cookies, storage APIs, network requests, service workers or telemetry. The restrictive page policy also blocks network connections and external resources.

Everything starts paused, including when reduced motion is requested. There are no transition animations. **Play steps** explicitly advances the fixed sequence every 1.8 seconds, stops at the final state and pauses when the document becomes hidden. Returning to the tab does not restart it. Opening the sample note also pauses playback.

## Inspection and limits

The scene exposes its current step, rule, camera, object count, queue count and overlap count as `data-*` attributes. The read-only `window.nudiscoRenderingDemo.snapshot()` function returns copies of the current geometry and recorded admissions for browser checks. It cannot change the scene.

Useful checks are: zero recorded overlaps throughout the whole-object sequence; exactly one in the center-only sequence; late admission at step 5 rather than step 4; stable identity on return; the four-object limit; paused initial/hidden-tab state; no external requests; and focus returning after the dialog closes.

This is an inspectable fixture, not a production renderer or a performance benchmark. It uses fixed horizontal camera positions and logical geometry; it does not establish zoom, multitouch, responsive-layout equivalence in a real world, every animation frame, or general accessibility conformance. Delayed retrieval is simulated by a step transition, not a request or timer. Browser/device checks actually performed belong in the repository's validation record.

The colors, objects and sample prose were created for this example. They do not reproduce a world from the nudiscoverse or define a shared design system. New example material follows der's MIT license; external works retain their own rights.
