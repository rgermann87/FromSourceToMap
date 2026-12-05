# Documentation Website: Preview and Publication

These instructions cover maintaining, previewing, and building the documentation website with Quarto. Quarto is used to build the website and is not required for the travel-diary data workflow. Readers can view a published GitHub Pages site directly in their browser.

## Open the preview

With Quarto installed, run this command from the repository root:

```powershell
quarto preview
```

Alternatively, use the preview helper from the repository root:

```powershell
.\website\preview.ps1
```

The helper uses Quarto from your `PATH` or, if available, the executable path saved in the local `.website-local/quarto-path.txt` file. That local configuration is not included in the repository. You can also specify the executable and port explicitly; replace the example path with your installation path:

```powershell
.\website\preview.ps1 -QuartoPath "C:\Tools\Quarto\bin\quarto.cmd" -Port 4200
```

The helper binds to `127.0.0.1`. Stop it with Ctrl+C when finished. The preview rebuilds when source files change.

## Where to edit

| File | Purpose |
|---|---|
| [`_quarto.yml`](../_quarto.yml) | Top menu, left sidebar, page order, search, and website settings. |
| [`website/styles.scss`](styles.scss) | Colours, typography, spacing, and responsive layout. |
| [`website/navbar-active.html`](navbar-active.html) | Highlights the current top-menu item and groups workflow pages under The guide. |
| [`index.qmd`](../index.qmd) | The website's welcome page. |
| [`resources.qmd`](../resources.qmd) | Script downloads and project links. |
| Existing `README*.md` files | The content of the instructions; continue editing these files normally. |
| The `.qmd` wrappers next to the READMEs | Website titles and includes; they do not duplicate the instructions. |
| [`website/readme-links.lua`](readme-links.lua) | Converts documentation links to website pages and avoids a duplicate main heading. |

`project.qmd` includes the main repository README as the About page. Instruction wrappers are placed beside their Markdown sources so that existing relative image and download paths still work. The website filter changes links only while rendering; it does not rewrite the original Markdown.

Run this command to create the static website:

```powershell
quarto render
```

Output goes to `_site/`. The output and local Quarto cache are ignored by Git. Use a local HTTP preview for search and other browser features; opening `_site/index.html` directly is useful for a quick look but may limit those features.

## Later publication on GitHub Pages

Previewing and rendering create local output. Publishing on GitHub Pages is a separate step, after the content and design have been reviewed. Choose one of the methods in the official [Quarto GitHub Pages guide](https://quarto.org/docs/publishing/github-pages.html), such as a GitHub Actions workflow or Quarto's publishing command.

The navigation options are documented in [Quarto Website Navigation](https://quarto.org/docs/websites/website-navigation.html); content reuse is explained in [Includes](https://quarto.org/docs/authoring/includes.html).
