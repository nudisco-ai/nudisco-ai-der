---
name: nudisco-ai-listening-clock
description: "Design and test browser audio scheduling driven by played media ranges, with independent story progress and specials that wait for a safe boundary. Use when seeks, skips, replay, changing airtime targets or overdue items make a playlist clock unreliable. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — listening clock

Separate the media clock, programme balance, story position and special-item deadlines. Make their policies explicit before changing a player. Preserve the owner's recordings, texts, playback controls and consent choices.

## Define what time means

Choose a counting policy: unique played media intervals per source load, every replayed interval, or elapsed playback time adjusted for rate. They answer different questions. For unique coverage, use the normalized union of `HTMLMediaElement.played` ranges for the current load. A seek gap, buffered range, elapsed timer or a click on Next is not played coverage. At 2× speed, two media seconds occupy one elapsed second; do not silently label media time as wall time or guaranteed audible attention.

Assign each source load an epoch. Flush its last available coverage before source replacement, then reset its accounted total. Capture an immutable epoch when an asynchronous operation or callback is created; do not read the mutable current epoch only when it runs. Check that captured epoch before accounting, completion or source changes, and ignore stale callbacks from earlier loads. Replaying an interval in the same epoch adds no new unique coverage; loading the same recording anew can count again under this policy. State whether bookmarks or reloads begin a new epoch.

```text
total = sum(end - start for each valid normalized played range)
delta = max(0, total - accounted_for_this_epoch)
accounted_for_this_epoch = max(accounted_for_this_epoch, total)
session_media_seconds += delta
```

Copy and validate a range snapshot before using it. Reject non-finite, reversed or out-of-duration intervals. Merge overlaps if working with synthetic or non-normalized input. Keep the previous accounted value when an observation is temporarily empty; a new epoch, not a smaller range total, authorizes reset. Capture accounting before processing completion, skip and source replacement. Do not infer that a larger `currentTime` means more listening.

For example, play 0–8, replay 3–6, seek and play 20–24, then load the same source afresh and play 0–4. Session credit is 8 → 8 → 12 → 16 seconds. Active playback at 1× totals 19 seconds; actual wall time also depends on pauses and loading.

## Balance durations, not track counts

Define which categories belong in each airtime budget. A short station interlude may advance the session clock while staying outside the readings-versus-stories budget. Track that programme denominator separately.

Accumulate a bounded debt in seconds: actual category coverage minus its desired coverage. Integrate the target across every threshold crossed by `delta`; do not charge an entire long interval at the final rate. For a piecewise-linear fraction, split at each breakpoint and integrate each segment with its endpoint average. For a step change, use the constant fraction on each side. Document the sign, clamp and scheduling decision. A positive debt can favor another category at the next boundary; it must not interrupt a recording merely to repair a percentage.

Treat target shares as scheduling preferences. Finite recordings, unavailable categories, explicit selections, repeat limits and debt clamps prevent exact short-session ratios. Do not describe target percentages as measured audience behavior.

## Keep each series independent

Maintain a next-episode identifier per series, separate from shuffle state and airtime debt. Advance only the expected episode after its declared completion rule succeeds. Choose and disclose that rule: for example, natural end plus complete unique coverage within an explicit tolerance. An `ended` event alone can follow a large forward seek. Manual Next, playback failure, direct selection of a later episode, or replay of an earlier episode must not complete the expected episode.

Define end-of-series behavior and unavailable-episode handling. Stop, loop or defer according to the intended experience; do not silently jump over a missing chapter. Keep progress in memory unless the user has already opted into the relevant application's persistence. Do not invent a new visitor identifier or consent migration.

## Defer specials without a backlog

Give each special its own deadline on the chosen clock. While a recording continues, retain one due state rather than enqueueing a copy at each missed interval. At an eligible natural end or explicit Next boundary, dispatch at most one special. Move its next deadline relative to actual dispatch, or the other expressly chosen anchor, rather than repeatedly adding intervals to a stale deadline. Skipping that special must not make it immediately due again.

Store the intended resume destination separately from the special's phases. Define priorities when several specials are due, prevent recursive re-entry, and preserve the pause state when switching sources. A special's own completion is not an ordinary dispatch boundary; a pending special must not overwrite the saved resume destination. An explicit selection should retain its documented behavior; do not surprise the listener with an unsolicited interruption.

## Test with a small deterministic catalogue

Exercise the actual scheduler with synthetic durations and event traces. Cover pause, overlapping range observations, backward replay, forward seeks, source replacement, stale callbacks, errors, natural completion with a gap, out-of-order episode selection, two independent series, long items crossing target thresholds, and multiple missed special deadlines. Verify counts after every transition. Bound event logs, queues and debt; state the lifetime of retained progress.

Use a silent simulator for scheduling logic and real browser media for media-event ordering, source changes, playback-rate effects and device interruptions. A simulation does not establish native playback, actual audibility, background behavior or accessibility. Report the tested policy and remaining gaps separately. This text workflow needs no hosted service, telemetry or repository example to be useful.

## Reference

Use the [HTML media specification](https://html.spec.whatwg.org/multipage/media.html#dom-media-played) for played ranges and the [MDN played reference](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/played) for the interface. Consult them when integrating with a particular browser; loading this skill does not request those pages.
