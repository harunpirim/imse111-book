# Agent instructions: turning a weekly draft into lecture notes

This repository is a Quarto book of IMSE 111 (Introduction to Industrial and Manufacturing Systems Engineering, NDSU) lecture notes. The notes will also become a textbook proposal. The instructor supplies one draft per week in `drafts/`. Your job is to turn that draft into a polished chapter.

## Inputs and outputs

| Input | Output |
|:--|:--|
| `drafts/week-XX-*` (md, docx, pdf, txt, ...) | `chapters/week-XX.qmd` (replace the stub) |
| Terms used in the draft | New entries in `data/glossary.yml` |
| Sources (draft + web research) | New entries in `references.bib` |
| Computational ideas | `notebooks/weekXX_<short_name>.ipynb` |
| Illustration idea | `images/weekXX/banner.jpg` (+ optional figures) |
| Status | Update the week's row in `index.qmd` (pill: Planned → Draft v1) and the table in `notebooks.qmd` |
| Learning games (if the chapter has one) | Keep the chapter's "Play" callout with `{{< game slug >}}`; games live in `games/` (see `games/README.md`) |

## Steps

1. **Read the draft completely.** Keep the instructor's scope, emphasis, examples, and order. Don't drop content. If something seems wrong, keep it, flag it in your summary, and suggest a fix.
2. **Start from `templates/chapter-template.qmd`.** Keep its section order: banner → objectives → story → main sections with a worked example → Colab card → activity → key takeaways → check your understanding → `::: keyterms` → further reading. Keep the heading ID `{#sec-week-XX}`.
3. **Highlight IE terms.** Wrap the *first* use of each important term in a section with `[term]{.term}`. Use `key="slug"` when the display text differs, for example plurals or abbreviations. Add any missing term to `data/glossary.yml` with `term`, `category` (reuse an existing category), and a plain, one or two sentence `definition` with no colons followed by spaces. A rendered term with a wavy red underline means its glossary entry is missing.
4. **Stories from the web.** Find one or two real, reputable stories (news, museums, professional societies, company case studies, government data). Verify every fact against the page. Never invent quotes, numbers, or URLs. Put each story in a `.story` box with `source` and `source-title`, and cite it with a `@misc` entry in `references.bib` that includes `url` and `urldate`.
5. **References.** Every factual claim needs a citation `[@key]`. Prefer primary or authoritative sources. Keep `references.bib` grouped (books, articles, web).
6. **Colab notebook.** Copy `notebooks/_template.ipynb`. Keep it short, run top to bottom without errors, and use only libraries available in Colab by default (numpy, pandas, matplotlib, scipy). Include "Try it yourself" exercises. Run it locally before linking it with `{{< colab weekXX_name.ipynb title="..." >}}`.
7. **Illustrations.** Generate a 16:9 banner in the house style: flat vector, NDSU green `#0A5640` and gold `#FFC82E`, off-white background, diverse people, no text. Save it to `images/weekXX/banner.jpg`. Use Mermaid for process diagrams. Every image needs a caption and `fig-alt`.
8. **Voice.** Write for first-year engineering students. Use short paragraphs, active voice, "you", and concrete numbers. Define every symbol. Use `$...$` for math, not `\( \)`.
9. **Render and check.** Run `quarto render --to html`. Fix all warnings (missing terms, citations, cross-references). Open the chapter and check the term tooltips, story boxes, Colab links, and the key-terms box.
10. **Summarize** what you changed, what you researched (with links), and anything the instructor should review.

## Conventions

- File names: `chapters/week-XX.qmd`, `notebooks/weekXX_snake_case.ipynb`, `images/weekXX/`.
- Cross-references: `@sec-week-03`, `@fig-...`, `@tbl-...`.
- Colab URLs come from `colab:` in `_quarto.yml`. Don't hard-code GitHub URLs.
- Don't edit `lua/` or `styles/` unless the task is about the build or design.
- Learning games live in `games/<slug>/` as static HTML, CSS, and JavaScript with no build step. Follow `games/README.md` to add one, run `node --test "games/**/*.test.js"` before committing, and list the game in `games.qmd`.

## Quantitative rigor standard

The mathematics of the course lives in Part IV, "The Quantitative Core" (`core/*.qmd`): mathematical modeling, probability, statistics, optimization, operations research models, and machine learning. Those files are named by topic, not by week, and their anchors are `#sec-core-...`, so renumbering the weekly chapters never touches them.

When a chapter in `chapters/` or `core/` uses a formula:

- **Define every symbol with its units** the first time it appears, and check that the units of both sides agree.
- **State the assumptions** before the result, in plain words. Say what breaks when an assumption fails.
- **Use the numbered blocks** for anything a student may be asked to state or use: `::: {#def-name}`, `::: {#thm-name}`, `::: {#exm-name}`, each with a `## Title` line, and `::: {.proof}` after a theorem. Every theorem gets a proof, or one sentence on why it is true and a citation for the proof.
- **Follow every result with a worked example** that uses concrete numbers and that a student can check by hand.
- **Keep the level first-year.** Algebra and a first look at calculus are fine in the main text. Put anything harder in a collapsed box: `::: {.callout-note title="Going deeper: ..." collapse="true"}`.
- **Don't re-derive in a weekly chapter.** Use the result, give one line of intuition, and point to the derivation, for example `@thm-eoq` or `@sec-core-optimization`.
- **Cross-reference** with `@thm-...`, `@exm-...`, `@eq-...`, `@fig-...`, `@tbl-...`, and `@sec-...` only. Refer to a definition by its name and section, not with `@def-...`.
- **Reuse the running examples** so numbers agree across chapters, games, and figures: the EOQ item (demand 1,200, order cost $5, holding cost $1.20, so $Q^* = 100$), the cereal filler (mean 16 oz, standard deviation 1 oz, samples of 9), the chairs-and-tables linear program (best corner (4, 8), profit $440), the coffee cart queue (40 arrivals and 48 services per hour), and the seven-activity project (10 weeks).
- **Recompute every number.** `core/check_numbers.py` holds one check for each number quoted in `core/`. Add a check when you add a number, and run `python3 core/check_numbers.py` before committing. It fails when the text and the arithmetic disagree.
- **Figures for the core** are drawn by `core/figures.py` in the house style and saved to `images/core/`. Run `python3 core/figures.py` after changing one.
- **Notebooks for the core** are `notebooks/core_<topic>.ipynb` and are listed in the second table of `notebooks.qmd`.
