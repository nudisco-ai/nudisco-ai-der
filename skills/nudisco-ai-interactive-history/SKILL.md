---
name: nudisco-ai-interactive-history
description: "Build and review virtualized histories of independently usable web interfaces, including cumulative erasure, stage-local controls and focus-preserving remounts. Use for recursive pages, evolving reading surfaces and interactive document histories. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — interactive history

Preserve the distinction between a historical interface, the shared content it
displays, and its mounted DOM. A previous rendition must remain usable after
its DOM has been removed and reconstructed. Keep the user's existing content,
navigation and creative rules authoritative.

## Define the history contract

Specify whether a new step derives from the latest rendition or the rendition
whose control was pressed. For a single cumulative sequence, every Continue
appends after the latest stage, including Continue controls in earlier stages.
Do not create an accidental branch. Define immutable source IDs, stage IDs,
stage-local state and the transformations allowed between stages.

For cumulative removal, record `firstMissingStage` once per removable key.
An element exists at stage `s` when it has no removal entry or its entry is
greater than `s`. Applying later removals must not rewrite earlier stages.
Derive removal candidates from the latest stage's saved logical display state,
including its query, displayed IDs, surviving controls and load-more visibility.
Do not derive them from mounted DOM or current viewport intersections: resting
and mounted renditions must produce the same candidates. Exclude Continue and
any intentional navigation escape. A logically hidden load-more control is not
a candidate.

Define the zero-candidate outcome even when source records survive behind a
query or lost controls. For an erosion sequence that continues blank, enter
the blank state without resurrecting controls or forcing hidden records into
view. Later Continue actions extend that blank state; old renditions remain
independently usable. Do not confuse exhausted visible pieces with deletion
of every shared source record.

## Separate state from presentation

Keep source records in one immutable store. Give each stage its own query,
filter, order, displayed IDs, expanded sections and pending-request revision.
Share unchanged immutable ID arrays and replace them when an interaction
changes that stage. Do not duplicate full source text or clone active iframes.

Apply that stage's removal ledger to every search, filter and pagination path.
Searching may reveal another surviving source record; it must not resurrect
an erased record or control. Change only the affected feed when typing so the
input, selection and focus remain intact. Rebuild saved expansion state during
remount. Prefix generated IDs and their label, description and fragment-link
references by stage, or use native wrapped labels without duplicate IDs.

If content arrives asynchronously, give each request a stage-local revision.
Ignore a response when its revision, stage or history instance is stale. Keep
the last readable result until the applicable request succeeds. A failed
request must not erase a stage or silently refill removed content.

## Virtualize without losing the reader

Mount nearby stages and replace distant stage bodies with measured-height
placeholders. Keep a stage mounted while it contains focus or intersects any
noncollapsed selection range. Check the whole range, for example with
`Range.intersectsNode`; checking only anchor and focus nodes misses intermediate
stages in a selection spanning several renditions. If range inspection is
unavailable or fails, conservatively retain content. A large selection can
enlarge the mounted set beyond the nearby stages. Reconsider pinned stages
after focus or selection leaves; an intersection observer alone may not fire
again.

Give each resting stage an accessible way to reopen it. A keyboard user must
not skip all offscreen controls because their DOM is absent. Explicit reopening
may focus a stage heading; ordinary append must not call focus, scroll, change
the hash or move the reader. Use delegated handlers or disconnect stage-owned
handlers and observers during teardown.

Measure before removal, preserve the placeholder's outer height, and clear the
fixed height only when rebuilding its content. Treat width changes, fonts,
late media and expanded content as possible height changes. Reserve media
space and test responsive remounts in a real browser before claiming stable
scroll behavior. DOM doubles cannot establish layout or native focus behavior.

Distinguish mounted-content cost from total history cost. Virtualization can
reduce live DOM while stage metadata and historical shells continue to grow.
When content is exhausted, use lightweight blank continuations if that is the
authored rule. Do not add an arbitrary endpoint, reset or hidden eviction to
the experience. Document finite browser memory and document-height limits;
choose an explicit retention policy only when the user asks for one.

## Verify the actual implementation

Use synthetic records and a deterministic removal sequence. Exercise:

1. Continue from an old stage; confirm that it extends the latest stage.
2. Independent queries, ordering and expansions before and after remount.
3. Removed records and controls across search, filtering and pagination.
4. Focus and selection pinning, including endpoints in stages 0 and 2 crossing
   stage 1, then unpinning without another scroll.
5. Append without a focus, hash or scroll request; separately measure the
   viewport in a native browser at wide and narrow sizes.
6. A delayed stale response, if the interface has asynchronous content.
7. Exhaustion, repeated blank continuations, reset and unsupported-observer
   fallback. Report mounted nodes and retained history separately.

Use the implementation's real event handlers or pure functions in regression
tests. Do not copy the algorithm into a second model and test only that copy.
State which results are source checks, simulated DOM observations or native
browser measurements. Keep examples optional: this workflow is usable without
an accompanying demo, library, installation or service.

## Deliver

For example, begin with fictional records A, B and C at stage 0. Stage 1
removes B. Searching stage 1 for B returns no record, while stage 0 can still
display it. Change stage 0's order to reverse after stage 1 exists; stage 1's
order remains unchanged. Press Continue in stage 0: stage 2 inherits stage 1's
state and loses one additional visible piece. It does not branch from stage 0
or restore B. Unmounting and reopening stage 0 must preserve its reversed order.

Explain the sequence rule, state ownership, removal invariant, mounting policy,
keyboard access, resource growth and observed test results. Preserve authored
words and private source boundaries. Add no persistent visitor state, remote
content collection or automatic publication merely to demonstrate a history.
