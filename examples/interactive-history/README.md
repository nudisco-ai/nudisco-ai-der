# nudisco ai — continue.

A synthetic, offline demonstration of the
[interactive-history skill](../../skills/nudisco-ai-interactive-history/SKILL.md).
Open `index.html` directly in a modern browser. It needs no server, account,
build step, remote asset or network connection. Opening the file runs its
inline JavaScript; loading the der plugin does not run this example.

## Try it

1. Read the first rendition of the fictional **field notes** journal. Try its
   search, category filters, order control, Load more and expandable notes.
2. Press **continue.** A new rendition is appended at the bottom with one
   additional visible piece removed. The viewport and focus are not moved by
   the append code. Scroll down when you want to inspect the new rendition.
3. Return to an earlier rendition. Its controls still belong to that stage.
   A Continue pressed there nevertheless extends the latest rendition.
4. Scroll between distant renditions. Nearby content mounts; distant bodies
   become placeholders of their measured height. Focus and every stage
   intersected by a selected passage stay mounted, including intermediate
   stages between the selection endpoints. A resting stage has a native **Open
   rendition** button for keyboard access.
5. Continue after every removable piece has gone. Each new page contains only
   **continue.** It does not restore content or invent an ending.
6. **Start again** clears this page's in-memory history and repeats the same
   seeded removal sequence. Reloading also starts a new session.

The small counts at the top describe the local demonstration, not visitors.
All six source records are newly written fictional examples.

## The mechanism

One immutable array holds the source records. A shared loss ledger maps each
removable key to its first missing stage. Earlier stages consult that stage
number, so later losses do not alter earlier renditions. New stages inherit
the latest stage's state, sharing unchanged immutable displayed-ID and
expanded-ID arrays. A local interaction replaces only that stage's arrays.

Removal candidates come from the saved logical display state: surviving
components, displayed record IDs and Load more visibility. They do not depend
on whether the DOM is mounted or the rendition is inside the viewport.
Logically hidden Load more buttons are excluded. Searching, sorting and
pagination always filter through the stage's loss ledger; they cannot restore
removed records or controls. Continue is outside the removal set. A fixed seed
makes the same interaction sequence reproducible without storing it anywhere.

When no logical display candidates remain, the next rendition is blank even
if the shared source still contains records hidden by a query or inaccessible
through removed controls. This is intentional: the example does not force
hidden records into view or restore a control. Subsequent Continue actions
remain blank, while old renditions can still use their own surviving controls.

IntersectionObserver requests nearby mounting. A fallback checks the finite
set of nonblank stage shells on scroll and resize when the
observer is unavailable. Focus and selection changes also reconsider pinned
stages. Selection ranges are checked against every content stage, not only
their endpoints; unavailable or failed range inspection conservatively retains
content. Blank continuations hold only a section and one button; they do not
retain a feed state or acquire another observer.

## Resource and accessibility limits

This reduces mounted content; it does **not** promise constant total memory.
Each click still adds a historical shell, including blank continuations. The
browser's document height and memory are finite. A selection spanning many
renditions can also keep more content mounted than the nearby region alone.
The demo does not silently
delete old pages, create a persistence record or set an artificial ending.

At the same width, unmounted shells retain their last measured outer height.
After resizing, a remounted stage can have a different natural height. Fast
scrolling may briefly show a resting placeholder. The example uses no remote
fonts or images and no transition animation, avoiding two sources of late
height changes, but that does not establish universal layout stability.

Native controls and wrapped labels avoid duplicate IDs. Each rendition has an
accessible section label. Explicitly opening a resting stage requests focus
on its reconstructed heading; append does not request focus. Print shows only
the first rendition so a long interactive session does not produce hundreds
of pages. Printing is a presentation aid, not an archive export.

## Verification scope

`tests/interactive_history_harness.cjs` executes this file's actual inline
script with small DOM and observer doubles. The Python test module runs it
when Node is available and explicitly skips it otherwise. Checks cover
cumulative losses, independent state, real event handlers, remounts, focus and
selection pinning across intermediate stages, conservative range-inspection
fallback, blank continuation allocation and reset.

The harness does not measure native layout, rendered contrast, screen-reader
output, browser text selection or physical-device focus/scroll behavior. It
does not fetch content, and the example has no asynchronous content request to
test. Native browser observations, when available, belong in the repository's
[validation record](../../docs/validation.md).

## Reuse

Adapt the newly written example under der's MIT license. Supply your own
content and decide which transformations are appropriate for it. The pattern
comes from nudisco ai's work on functional recursive reading surfaces; this
file does not distribute the original site's writing, artwork or private
production source. The skill remains usable without this example.
