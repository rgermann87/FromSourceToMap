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
| [`presentation.qmd`](../presentation.qmd) | Presentation page, embedded PDF, and download links. |
| [`D4_Literatur/BIBLIO_README.md`](../D4_Literatur/BIBLIO_README.md) | Bibliography, including the Digital Humanities references. |
| Existing `README*.md` files | The content of the instructions; continue editing these files normally. |
| The `.qmd` wrappers next to the READMEs | Website titles and includes; they do not duplicate the instructions. |
| [`website/readme-links.lua`](readme-links.lua) | Converts documentation links to website pages and avoids a duplicate main heading. |

`project.qmd` includes the main repository README as the About page. Instruction wrappers are placed beside their Markdown sources so that existing relative image and download paths still work. The website filter changes links only while rendering; it does not rewrite the original Markdown.

`presentation.qmd` displays [`C1_Presentation/VisualisationPlaces1.pdf`](../C1_Presentation/VisualisationPlaces1.pdf). After revising the PowerPoint, export a new PDF to that path using **Slides**, with hidden slides excluded. This publishes the visible slides without speaker notes. Quarto copies the PDF through the explicit `project.resources` entry in `_quarto.yml`. Rebuild the website after updating it.

The embedded PDF uses a locally bundled [PDF.js viewer](vendor/pdfjs/README.md), licensed under Apache 2.0, with site colours in [`website/pdf-viewer-theme.css`](pdf-viewer-theme.css). Both are copied through `project.resources`; the viewer does not require OneDrive or an external CDN.

When changing the PDF viewer colours, update the cache keys in `presentation.qmd` (`theme=...`) and `website/vendor/pdfjs/web/viewer.html` (`v=...`) to the first eight characters of the stylesheet's SHA-256 hash. This makes the browser load the revised viewer and stylesheet instead of cached colours.

Run this command to create the static website:

```powershell
quarto render
```

Output goes to `_site/`. The output and local Quarto cache are ignored by Git. Use a local HTTP preview for search and other browser features; opening `_site/index.html` directly is useful for a quick look but may limit those features.

## Colour choices

Codex selected this palette for a design experiment requested by Raphael Germann. The aim is to relate the guide to the [BEBB edition](https://bebb.unibas.ch/) while giving its documentation a recognisable identity. The reasons below describe the intended visual effect.

| Colour | Role | Reason for the choice |
|---|---|---|
| Paper white `#faf8f3` | Main background | A restrained reference to the paper sources, with a plain surface for reading the instructions. |
| Dark ink `#302e2a` | Header, headings and body text | A strong contrast against the pale background, forming a quiet frame around the colourful map and source images. |
| Brick red `#8c3b2e` | Links, buttons and active sidebar items | An accent related to the red used by the BEBB, making interactive elements distinct from ordinary text. |
| Light sand `#eeeae2` | Sidebar and PDF toolbar | A subtle separation between navigation and content that belongs to the same warm palette. |
| Pale peach `#ffe3cb` | Active and hovered header links | A light accent that remains legible against the dark header; the existing underline identifies the active page. |

The experiment changes colours throughout the website and PDF viewer. Fonts, spacing, navigation order and responsive layout follow the existing design. Colour settings are in `_quarto.yml`, `website/styles.scss` and `website/pdf-viewer-theme.css`.

## Publish on GitHub Pages

The [publishing workflow](../.github/workflows/publish.yml) installs Quarto 1.11.9, renders the complete website, and deploys the generated `_site/` directory. It runs whenever changes are pushed to `main` and can also be started manually. Code execution remains disabled by the project's `execute: eval: false` setting.

Set up GitHub Pages once:

1. Open the repository's [Settings → Pages](https://github.com/rgermann87/FromSourceToMap/settings/pages).
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Commit and push the project files, including `.github/workflows/publish.yml`, to `main`.
4. Open the repository's **Actions** tab and wait for **Publish Quarto website** to finish successfully. If the files were already pushed before changing the Pages setting, rerun the workflow or use **Run workflow**.
5. Open [the published website](https://rgermann87.github.io/FromSourceToMap/) and check the navigation, sidebar, images, and downloads.

The website URL is configured as `website.site-url` in `_quarto.yml`. Update it, the repository links, and these instructions if the repository name changes.

Quarto creates the navigation and sidebar when rendering the website. Publishing the source files directly through the default Jekyll build can instead display the repository README without the Quarto layout. The workflow above publishes the complete rendered site, including its styles, JavaScript, and images. `_site/` and `.quarto/` remain ignored by Git.

For further details, see the official [Quarto GitHub Pages guide](https://quarto.org/docs/publishing/github-pages.html) and [GitHub's custom Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

The navigation options are documented in [Quarto Website Navigation](https://quarto.org/docs/websites/website-navigation.html); content reuse is explained in [Includes](https://quarto.org/docs/authoring/includes.html).
