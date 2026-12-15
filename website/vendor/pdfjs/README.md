# Bundled PDF.js viewer

PDF.js v6.5.438 by Mozilla and individual contributors is bundled locally so the presentation page can display its PDF without a browser PDF plugin or a third-party hosting service.

- Source: <https://github.com/mozilla/pdf.js/releases/tag/v6.5.438>
- Distribution: `pdfjs-6.5.438-dist.zip`
- Licence: Apache 2.0; see [LICENSE](LICENSE). Component-specific notices supplied in the distribution are retained.
- Unused source maps and the sample PDF are omitted.
- Local changes to `web/viewer.html`: presentation-specific document title and a versioned link to the site's `website/pdf-viewer-theme.css`. The upstream viewer code is otherwise unchanged.

When updating PDF.js, use an official Mozilla release, retain its licence and component notices, reapply the two HTML changes, and test the embedded presentation. The PDF path is passed through the `file` parameter of the iframe in `presentation.qmd`.
