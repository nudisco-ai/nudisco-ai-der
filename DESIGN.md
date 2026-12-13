---
version: alpha
name: nudisco ai — Original reading surface reference
description: A scoped reference for the ordinary Original reading surface, derived from supplied source; not a theme for every world in the nudiscoverse.
omitted:
  - section: motion
    reason: Existing authored effects have separate timing; this reference defines no shared animation scale.
colors:
  primary: "#003B6F"
  surface: "#181818"
  on-surface: "#FFFFFF"
  control-stroke: "#0C6182"
  signal: "#00B6A3"
  focus: "#67E6D0"
  accent-lilac: "#CC9CDF"
  accent-magenta: "#EA428B"
  accent-violet: "#652D87"
typography:
  root:
    fontFamily: monospace
    fontSize: 16px
  body:
    fontFamily: monospace
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: 0em
spacing:
  column-max: 780px
  side-desktop: 16px
  side-mobile: 12px
  mobile-breakpoint: 620px
  post-top-desktop: 38px
  post-bottom-desktop: 42px
  post-top-mobile: 34px
  post-bottom-mobile: 38px
rounded:
  control: 0px
components:
  reading-surface:
    background: "{colors.surface}"
    text: "{colors.on-surface}"
    typography: "{typography.body}"
  ordinary-link:
    text: "{colors.signal}"
    emphasis: "{colors.focus}"
  control:
    background: "{colors.surface}"
    text: "{colors.on-surface}"
    border: "{colors.control-stroke}"
    focus: "{colors.focus}"
    radius: "{rounded.control}"
---

# nudisco ai — Original reading surface reference

## Overview

Writing leads. The ordinary Original surface uses a charcoal field, white reading text, monospace typography and quiet blue and teal structure. This reference records that surface for inspection and careful maintenance. It does not add a website to der or prescribe a shared theme for Neodisco, Magic, Void, Space, Radio or other independent worlds.

The December 13, 2026 source snapshot sets the ordinary page, post and control backgrounds to `#181818`. The scoped rules near the end of [`style.css`](https://nudisco-ai.whoismister-e.workers.dev/style.css) override the earlier theme declarations. The reviewed stylesheet has SHA-256 digest `52a202cb056b0b93854ddfdf2a0d29adda761fabc7468eb64d5adbd81fd3a4d2`. The linked live asset may change independently.

The token layout follows the [Google Labs DESIGN.md alpha specification](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md). Alpha is the format version, separate from der's package version. The token set is deliberately small and describes only observed values.

## Colors

| Token | Value | Observed role |
| --- | --- | --- |
| `surface` | `#181818` | Ordinary page, reading field and controls. |
| `on-surface` | `#FFFFFF` | Authored reading text. |
| `primary` | `#003B6F` | TARDIS blue structure, separators and selection fill. |
| `control-stroke` | `#0C6182` | Ordinary control borders. |
| `signal` | `#00B6A3` | Metadata, captions and ordinary links. |
| `focus` | `#67E6D0` | Ordinary hover and keyboard focus emphasis. |
| `accent-lilac` | `#CC9CDF` | Selective accents within authored compositions. |
| `accent-magenta` | `#EA428B` | Selective accents within authored compositions. |
| `accent-violet` | `#652D87` | Selective accents within authored compositions. |

Keep white as the reading color. Structural blue is not a substitute for a readable text color on charcoal. Preserve existing component-specific states and verify contrast when adapting these values to a new interface. This source reference is not an accessibility certification.

The selection pair is white text on TARDIS blue. The three selective accents do not establish new success, warning or error semantics. Neodisco's Astra Midnight palette and the other worlds' palettes remain separately scoped.

## Typography

The final font-family override is `monospace`; it uses the reader's available system font. The source root size is `12pt`, represented as the equivalent `16px` token. Ordinary post text is `1rem`, normal weight, with a final line-height of `1.7` and maximum measure of `70ch`.

Post headings and metadata retain their existing responsive sizing. Their complete scale is outside this compact token set. Do not infer a new nine-level type system, introduce a remote font dependency, or normalize authored capitalization to match interface styling.

## Layout

The content column is centered and capped at `780px`. Its usual width is `min(780px, calc(100% - 32px))`; at viewports up to `620px`, the side allowance becomes `24px` in total. The header, feed and footer share the column's alignment.

Posts use `38px` above and `42px` below on the larger layout, changing to `34px` and `38px` on the smaller layout. Reading text stays within the final `70ch` measure. These are observed component measurements, not a newly invented spacing scale. Preserve wrapping, selectable text and keyboard access when adapting the layout.

## Elevation & Depth

The ordinary post field is flat charcoal. Color, spacing and thin separators establish hierarchy; ordinary posts have no card shadow. Authored visual compositions can have their own treatment. Do not flatten those separately scoped compositions merely to make this reference universal.

## Shapes

Ordinary search, sort, filter and load controls have square corners. The `0px` control-radius token describes those controls only. It does not impose a new shape on artwork or unrelated worlds.

## Motion & Micro-interaction

Ordinary visible links use color and underline feedback without a new background fill. Standard keyboard focus uses a visible outline; keep focus behavior distinguishable from hover alone. Check reduced-motion preferences when adapting authored effects.

This reference defines no shared duration tokens. Preserve authored animation timing in its own component, and assess performance with actual measurements before changing it. New effects require a functional purpose.

## Voice & Content Strategy

Keep the project names **nudisco ai** and **nudisco ai der** lowercase. Interface copy should be warm, direct and useful. Preserve proper names, source attribution, authored punctuation and deliberate emphasis in the writing itself. A visual treatment never grants permission to rewrite signed words.

Keep the reading experience central. Discovery details, personal production history and private material do not belong in a general design reference. Documentation describes appearance and behavior; it does not grant rights to the original writings, characters or artwork.

## Components

The tokens describe three ordinary component roles: a reading field, a visible link and a control. They are reference data, not bundled runtime components. Preserve media captions, proportions and intentional image-warning gates. Original remote references and uploaded artwork retain their own identities and permissions.

When reusing the general principles elsewhere, supply that project's own words and assets. Der's license applies to the new reference material as described in [README.md](README.md); it does not relicense external creative works.

## Do's and Don'ts

- Keep the ordinary reading field uncluttered and the text selectable.
- Resolve colors from the final scoped source rules; earlier declarations may be superseded.
- Preserve keyboard focus, reduced-motion handling and responsive wrapping.
- Treat each world as a distinct design context.
- Do not add tracking, visitor identifiers or remote font requests to reproduce the appearance.
- Do not turn structural colors into universal text or status colors.
- Do not include private source, artwork, hidden-route inventories or character canon in a design-token package.
