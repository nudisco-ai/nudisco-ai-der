# nudisco ai — small hours

A one-file publishing starter with original sample words and a quiet reading layout. It is optional repository material, separate from the seven text skills and the immersive-rendering demonstration.

## Open and make it yours

1. Copy `index.html` into a new directory for your own page. Open that copy in a browser. No server, account, build step or package installation is required.
2. Open the same file in a text editor. Replace the page title, description, author metadata, visible name, sample notes and footer with your own material. Keep the headings and navigation targets in agreement.
3. Adjust the color variables and layout in the inline `<style>` block if useful. Check readable contrast, keyboard focus and small screens after changing them.
4. Reopen or reload the local page, follow its in-page links, use Tab and the skip link, zoom the page, and check print preview. The navigation has working section targets; there are no placeholder buttons or forms.
5. If you decide to publish your copy, use your existing publishing process and review the resulting deployed page separately. Copying this file does not publish it.

The source uses system fonts and inline CSS. It contains no JavaScript, external assets, storage calls, forms or automatic refresh. Its links point to sections of the same document. The document's content policy restricts resource loading and disallows connections, base URLs and form submissions. New scripts, images, fonts or remote links need a fresh review and may require a deliberate policy change.

## Visual styling

Lavender paper, deep purple ink and a small four-point star give this example a quiet connection to der's rendering demonstration. The warm highlight, star and margin-note shadow use only local CSS. The original words, typography, navigation and layout are retained; print rules return the palette to dark text on white and remove the decorative background and shadow. Adjust the color variables and `.wordmark::before` rule to make a different version.

## Review it locally

From the der repository root:

```bash
python3 tools/inspect_site.py examples/offline-starter
```

The inspector checks recognized source patterns without running the page. A result with no recognized patterns is limited source evidence, not a privacy or accessibility certificate. Its [coverage and limits](../../docs/site-inspector.md) describe what remains unexamined.

This starter has a skip link, semantic landmarks, named sections, visible focus rules, flexible columns and a print stylesheet. It has no animation. These are design choices in the source; they do not prove keyboard operation, screen-reader output, contrast in every state, responsive rendering or print layout across browsers. Native browser and assistive-technology checks have not been completed for this release. Test your edited copy with the browsers and devices you intend to support.

When hosted, the HTML document must be fetched. Hosting response headers, redirects, access logs, browser caches, extensions and any added resources are separate from this file. Source inspection cannot establish those behaviors.

## Scope and rights

The sample name, prose, colors and layout were created for this starter. They do not reproduce an existing nudisco ai world or set a theme for other nudisco ai projects. The new material is covered by der's [MIT license](../../LICENSE); preserve the applicable license notice with copies. Visible sample branding can be replaced. Other nudisco ai writings, characters, artwork and projects retain their own rights.
