# Visual library

Teaching figures and tables for the book, built once and reused everywhere: in chapters, in the
[Visual Study Guide](../visual-guide.qmd) appendix, and in lecture slides.

| You want to | Do this |
|:--|:--|
| See what exists | Open [`INDEX.md`](INDEX.md), or the Visual Study Guide in the rendered book |
| Put a visual in a chapter | Paste its include line, for example `{{< include /visuals/_fig-eoq-cost-curves.qmd >}}` |
| Refer to it in the text | `@fig-eoq-cost-curves` or `@tbl-eight-wastes` |
| Use a figure in slides | Take `images/figures/<id>.png` (1760 px wide) or `<id>.svg` (vector) |
| Change a caption, alt text, or note | Edit [`catalog.yml`](catalog.yml), then run `python visuals/build.py --no-draw` |
| Change a table | Edit `tables/<id>.md`, then run `python visuals/build.py --no-draw` |
| Change or add a figure | Edit `figures/*.py` and `catalog.yml`, then run `python visuals/build.py <id>` |

The include files (`_fig-*.qmd`, `_tbl-*.qmd`), `INDEX.md`, and `visual-guide.qmd` are generated.
Don't edit them by hand. Quarto doesn't need Python to build the book, because everything the
script writes is committed.

Use each include line once in the book. The label inside it (`fig-<id>` or `tbl-<id>`) has to be
unique. The study guide shows every visual without a label, so it never clashes with a chapter.

## Rebuilding

```bash
pip install matplotlib numpy pyyaml
python visuals/build.py            # everything
python visuals/build.py eoq gantt  # only figures whose id contains one of these words
python visuals/build.py --no-draw  # includes, study guide, and index only
```

Figures use Source Sans 3, the book's body font. Put the `.ttf` files in `visuals/fonts/` (not
committed) or install the font on your computer. They are in the `TTF` folder of the
[adobe-fonts/source-sans](https://github.com/adobe-fonts/source-sans/releases) release. Without the
font the script falls back to DejaVu Sans, and the spacing of labels will shift a little.

## House style

All figures share `figures/style.py`.

- **Color.** NDSU green `#0A5640` carries the structure. NDSU gold `#FFC82E` marks the one thing a
  student should look at first, so use it once per figure. Blue is a second series, and red means a
  problem. Color never carries meaning alone. Every colored element also has a label, a line style,
  or a position that says the same thing.
- **Type.** Source Sans 3, never smaller than 9.5 pt at the 8 inch figure width.
- **Labels.** Label lines and regions directly. Don't use a legend.
- **Background.** Off-white `#FBF9F3`, so a figure reads as a card in light and dark mode.
- **No title inside the figure.** The caption does that job, and the figure stays reusable on a slide.

## What makes a figure or table good for teaching

1. **One idea.** If the caption needs "and", make two visuals.
2. **Numbers that match the text.** A figure uses the same numbers as the worked example or table
   next to it, and where it can, the same numbers as the old lecture slides and the learning games.
   The EOQ figure, the control chart, the Monte Carlo strip, and the compound interest curve all
   reuse the slide examples. The linear programming figure uses the Corner Hunter numbers.
3. **Something familiar.** Every table has a column with an everyday or campus example.
4. **A caption that says what to see**, followed by the source.
5. **Alt text that gives the numbers**, so a student using a screen reader gets the same content.
6. **Made-up data is labeled as made up** in the caption.
7. **Tables stay small.** Aim for five columns and eight rows at most, put the name of the thing in
   the first column in bold, and keep the wording parallel down each column.
8. **Glossary terms.** Use `[term]{.term}` in a table only for terms already in `data/glossary.yml`.

## Sources

Sources that `references.bib` did not have when the library was added are in
[`visuals.bib`](visuals.bib), which `_quarto.yml` loads next to `references.bib`. The note at the top
of that file says how to fold it into `references.bib`.
