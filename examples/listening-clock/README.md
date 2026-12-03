# Time in the telling

A silent, self-contained **nudisco ai der** example of listener-relative scheduling. Open `index.html` directly in a browser. There are no recordings, dependencies, external assets, network requests or saved preferences. The title and catalogue are synthetic; this does not run or reproduce the nudisco ai station.

## Try it

1. Press **Advance 15 s** while paused. Simulated elapsed time grows; the credited media clock stays at zero.
2. Press **Play**, then **Advance 15 s**. The first 15 seconds become a colored interval on the timeline.
3. Seek back to zero and advance again. The same interval is not counted twice in this source load.
4. Seek forward to 60 and advance. The unplayed gap remains empty. A jump of the playhead does not earn time.
5. Load **Harbor / 1**, seek near its end, then play to the boundary. Its series position does not advance: most of the episode was never covered.
6. Load **Harbor / 1** afresh and play to the boundary without seeking. Only Harbor advances. Orbit keeps its own next episode.
7. Load **A longer letter** and play to its boundary. Although several nominal deadlines were crossed, only one station interlude is selected. The next deadline is measured from that dispatch.

Each advance stops at the current recording's boundary; unused requested seconds are not applied to a second recording. The clock moves only when a button is used. Nothing starts a timer or plays sound. Manual loading preserves the play/pause choice, counts as a fresh load, and deliberately postpones the automatic schedule until a later natural or Next boundary.

## Exact policies

| State | Rule in this example |
| --- | --- |
| Credited media | Union of distinct played intervals in the current load; reload begins a new accounting epoch. |
| Simulated elapsed time | Requested time while paused, or traversed time while playing at the example's fixed 1× rate. A replay can increase elapsed time without new credit. |
| Programme balance | Readings and stories only. The 12-second interlude advances the media clock but not this budget. |
| Reading target | 50% of the first 120 programme seconds, then 25%. An interval crossing 120 is split at the change. |
| Reading debt | Actual reading credit minus desired credit, clamped to −120…120 seconds. Positive debt favors a story at the next automatic selection. |
| Story position | Three episodes per series; advance only the currently expected episode after full coverage and natural completion. A finished series stops. |
| Specials | First due at 120 credited media seconds. One pending item, served at a natural or Next boundary. Next due 180 media seconds after actual dispatch. |
| State limits | Ten recent event lines, at most 10,000 loads, and a 24-hour simulated session. Integer-second actions and finite recordings bound the per-load interval set. Reset clears this page's RAM state. |

Debt is a scheduling preference, not a promised airtime ratio. Direct selections can override it; once both story series finish, readings remain available. Skipping a selected story does not advance it. Seeking to the exact endpoint does not create a natural completion; seek back, reload or press Next.

The interface shows the current range set, load number, two series cursors, special deadline and bounded debt. **Inspect state** provides a detached snapshot for review. The only JavaScript API is `window.nudiscoListeningClock.snapshot()`, which returns a detached copy and does not mutate the simulation.

## Adapt the technique

The [listening-clock skill](../../skills/nudisco-ai-listening-clock/SKILL.md) explains how to adapt the policies to another player. In a real media element, [played](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/played) describes media ranges, not elapsed wall time or proof that a person heard them. The [HTML media specification](https://html.spec.whatwg.org/multipage/media.html#dom-media-played) defines that interface. Source replacement, asynchronous media events, buffering, playback rate and device interruptions require a real integration and browser tests; this synchronous simulator has none of those mechanisms.

The source keeps the accounting, scheduler and DOM rendering separate. It uses native buttons, a range input, a select, a text event log and a labeled SVG. No framework or build step is required. Its palette belongs to this example and is not a prescription for other worlds in the nudiscoverse.

## Verification scope

`tests/listening_clock_harness.cjs` executes this HTML's actual inline script with small DOM doubles. `tests/test_listening_clock.py` exposes those cases through the repository's standard unittest command and explicitly skips them if Node is unavailable. They check range accounting, threshold integration, series completion, special dispatch, limits, controls and reset. They are not browser layout, keyboard, screen-reader, sound or background-playback tests. See the repository's [validation notes](../../docs/validation.md) for separately recorded native checks.

New der code and synthetic example content are covered by the repository's MIT license. Other nudisco ai writing, recordings, artwork and private production material are outside this example.
