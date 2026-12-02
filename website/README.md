# Website preview

This repository now has a Quarto website scaffold. It is a local preview; no GitHub Pages publishing settings have been changed.

## Open the preview

With Quarto installed, run this command from the repository root:

```powershell
quarto preview
```

Alternatively, use the helper, which also supports the portable Quarto prepared for this workspace:

```powershell
.\website\preview.ps1
```

You can specify another portable executable and port:

```powershell
.\website\preview.ps1 -QuartoPath "C:\Tools\Quarto\bin\quarto.cmd" -Port 4200
```

The helper binds to `127.0.0.1`. Stop it with Ctrl+C when finished. The preview rebuilds when source files change.

## Where to edit

| File | Purpose |
|---|---|
| `_quarto.yml` | Top menu, left sidebar, page order, search, and website settings. |
| `website/styles.scss` | Colours, typography, spacing, and responsive layout. |
| `index.qmd` | The website's welcome page. |
| `resources.qmd` | Script downloads and project links. |
| Existing `README*.md` files | The content of the instructions; continue editing these files normally. |
| The `.qmd` wrappers next to the READMEs | Website titles and includes; they do not duplicate the instructions. |
| `website/readme-links.lua` | Converts documentation links to website pages and avoids a duplicate main heading. |

`project.qmd` includes the main repository README as the About page. Instruction wrappers are placed beside their Markdown sources so that existing relative image and download paths still work. The website filter changes links only while rendering; it does not rewrite the original Markdown.

Run this command to create the static website:

```powershell
quarto render
```

Output goes to `_site/`. The output and local Quarto cache are ignored by Git. Use a local HTTP preview for search and other browser features; opening `_site/index.html` directly is useful for a quick look but may limit those features.

## Later publication on GitHub Pages

When the content and design are ready, the site can be published using a GitHub Pages workflow or Quarto's publishing command. Publication has not been configured or started here. Review the official [GitHub Pages guide](https://quarto.org/docs/publishing/github-pages.html) before choosing a publishing method.

The navigation options are documented in [Quarto Website Navigation](https://quarto.org/docs/websites/website-navigation.html); content reuse is explained in [Includes](https://quarto.org/docs/authoring/includes.html).
