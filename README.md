# The Live Textbook of Physical Chemistry 1

GitHub repository of the Live Textbook of Physical Chemistry 1 by Dr. Peverati, Florida Institute of Technology.

The book is written in Markdown (`.qmd` files) and built with [Quarto](https://quarto.org). R and RStudio are **not** needed.
The previous bookdown version is preserved on the branch `bookdown`.

---

## How to update and rebuild the book

### 0. One-time setup (new computer)

1. Install Quarto from <https://quarto.org/docs/get-started/> (it includes everything needed for the website and the Typst PDF).
2. For the LaTeX PDF (`pchem1.pdf`), install TinyTeX once:
   ```bash
   quarto install tinytex
   ```
3. Any text editor works. VS Code or Positron with the Quarto extension gives a preview button.

### 1. Edit

- Chapters are `01_Basis.qmd` … `14_Kinetics.qmd`; the appendix (thermodynamic data tables) is `A1_Appendix.qmd`; the preface is `index.qmd`.
- The chapter order is the `chapters:` list in `_quarto.yml`.
- New figures go in `img/`. The plots and drawings come from `scripts/make_figures_*.py`; run one from this folder as `python3 scripts/make_figures_ch2.py img` (needs numpy, scipy, matplotlib).
- **Figure style: Coulomb6** (<https://peverati.github.io/Coulomb6/>, set in `scripts/figstyle.py`). Six colors in order: black, cyan, wine, orange, green, indigo; axis labels as symbol/unit (`P/bar`); figures are drawn at their printed size, so the `width` in the `.qmd` must be the fraction given in the script (1 = 4.5 in, the text width of the PDF).
- **Going back to an old drawing:** nine Keynote drawings were redrawn in December 2026. The old files are still in `img/`; to use one again, put its name back in the `.qmd` (and check the colors named in its `fig-alt`):

  | New (in use) | Old |
  |---|---|
  | `ch2_piston.png` | `OEP_Figures.004.jpeg` |
  | `ch3_joule.png` | `OEP_Figures.006.jpeg` |
  | `ch3_piston_cycle.png` | `OEP_Figures.005.jpeg` |
  | `ch4_joule_cycle.png` | `OEP_Figures.008.jpeg` |
  | `ch4_heat_engine.png` | `OEP_Figures.009.jpeg` |
  | `ch4_refrigerator.png` | `OEP_Figures.010.jpeg` |
  | `ch5_spontaneity.png` | `OEP_Figures.011.jpeg` |
  | `ch11_joule_thomson.png` | `OEP_Figures.015.jpeg` |
  | `ch13_osmosis.png` | `OEP_Figures.035.jpeg` |

### 2. Preview while writing

```bash
quarto preview
```

This opens the book in the browser and reloads it every time you save. Stop it with Ctrl+C.

### 3. Build the website and the PDF

```bash
quarto render
```

Everything goes into `docs/` (the website and `docs/pchem1.pdf`). Quarto empties `docs/` at every render and rebuilds it, so never put files there by hand: the previous edition (`old/`) and the redirects from the former `/new/` address (`new/`) are copied in as resources listed in `_quarto.yml`. Check for warnings at the end of the output. Never use `quarto render --to html` or `--to pdf` alone, or the other format disappears.

### 4. Publish

```bash
git add -A
```

```bash
git commit -m "Describe the change"
```

```bash
git push
```

GitHub Pages serves the `docs/` folder of the `master` branch; the site updates a minute or two after the push.

- **Current edition (this Quarto book):** `docs/` → <https://peverati.github.io/pchem1/>
- **Previous edition (bookdown, frozen):** built files in `old/`, copied to `docs/old/` → <https://peverati.github.io/pchem1/old/>. Its sources are on the `bookdown` branch; don't edit those files on `master`.
- **Former address of this edition:** the pages in `new/` (copied to `docs/new/`) redirect `/pchem1/new/…` links to the same page at `/pchem1/…`.

---

## Writing cheat sheet

| What | How |
|---|---|
| Numbered equation | `$$ E = h\nu $$ {#eq-planck}` |
| Figure | `![Caption.](img/file.png){#fig-name fig-alt="Description for screen readers" width="80%"}` |
| Table | Markdown table, then a line `: Caption. {#tbl-name}` |
| Section label | `## Title {#sec-name}` |
| Reference | `@eq-planck`, `@fig-name`, `@tbl-name`, `@sec-name` (Quarto adds "eq.", "figure", "table", "section", "chapter"). Use `@Fig-name` at the start of a sentence; `[@fig-name]b` for a panel. |
| Unnumbered heading | `## Title {.unnumbered}` |
| Definition / exercise | `::: {#def-name}` … `:::` and `::: {#exr-name}` … `:::`; reference with `@def-name`, `@exr-name` |
| Collapsible answers | `::: {.callout-tip collapse="true" icon="false"}` / `## Answers` / … / `:::` |

Every image needs `fig-alt` (accessibility).

---

## Files

- `_quarto.yml`: book settings (title, chapter list, website theme, PDF layout). The website shows the series name (`book: title`) in the top bar. The volume title, **Which Way and How Fast**, with the subtitle *Thermodynamics, Equilibria, Solutions, and Chemical Kinetics*, appears on the PDF title page (`\title{...}` in the PDF header and `subtitle:` under `pdf:`) and at the top of the preface (`subtitle` and `description` in the front matter of `index.qmd`, with the series line written in `quarto.css`); `book: description` repeats it for search engines.
- `pdf-style.tex`, `pdf-fixes.lua`, `fonts/`: PDF look, the same as in P-Chem 2. The PDF is built with XeLaTeX in STIX Two (text, headings, and math), with the static font files in `fonts/` (SIL Open Font License, `fonts/OFL.txt`, from github.com/stipub/stixfonts v2.13). `pdf-style.tex` sets the headings, captions, running heads, gray boxes, and vertically centered table cells; `pdf-fixes.lua` writes equation references as "Eq. (5.7)" (on the website, `quarto.css` does it) removes the empty line after each answer choice of the study questions, and gives the questions a hanging indent (with `.question` in `quarto.css`).
- `quarto.css`, `punctuation.html`, `sidebar-toc.html`: website layout and tweaks (top bar with title, tools, and the group logo in light/dark versions; left sidebar with search and expandable chapter sections; no right-hand column; caption contrast; scrollable equations and wide tables; no line breaks before punctuation after math).
- `mathjax-macros.html`: the `\standardstate` symbol for the website (the PDF defines it in `_quarto.yml`).
- `scripts/sidebar_sections.py`: post-render step that builds the sidebar section lists.
- `_quarto-typst.yml`: optional Typst PDF, `quarto render --profile typst --to typst` (output in `_book-typst/`, not published).
- `_bookdown-archive/`: the former bookdown sources and the conversion script, for reference only.

Old bookdown page names (e.g. `GibbsFree.html`) redirect to the new pages (`09_Gibbs.html`).

---

## License

- **Book text and figures:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/), see `LICENSE`. You may share and adapt the book for non-commercial purposes, with attribution, under the same license. Commercial reproduction or resale requires the author's permission. Third-party images (e.g., from Wikipedia) keep their own licenses, as credited in the book.
- **Scripts in `scripts/`:** MIT License, see `scripts/LICENSE`.

This licensing applies from 10 November 2026. Earlier versions of the book remain under the license they were released with (CC BY 4.0 in `LICENSE`; the preface stated CC BY-SA 4.0).
