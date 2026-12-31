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
5. **References.** Every factual claim needs a citation `[@key]`. Follow the citation standard below. Keep `references.bib` grouped (books, articles, web).
6. **Colab notebook.** Copy `notebooks/_template.ipynb`. Keep it short, run top to bottom without errors, and use only libraries available in Colab by default (numpy, pandas, matplotlib, scipy). Include "Try it yourself" exercises. Run it locally before linking it with `{{< colab weekXX_name.ipynb title="..." >}}`.
7. **Illustrations.** Generate a 16:9 banner in the house style: flat vector, NDSU green `#0A5640` and gold `#FFC82E`, off-white background, diverse people, no text. Save it to `images/weekXX/banner.jpg`. Use Mermaid for process diagrams. Every image needs a caption and `fig-alt`.
8. **Voice.** Write for first-year engineering students. Use short paragraphs, active voice, "you", and concrete numbers. Define every symbol. Use `$...$` for math, not `\( \)`.
9. **Render and check.** Run `quarto render --to html`. Fix all warnings (missing terms, citations, cross-references). Open the chapter and check the term tooltips, story boxes, Colab links, and the key-terms box.
10. **Summarize** what you changed, what you researched (with links), and anything the instructor should review.

## Citation standard

The book is a textbook proposal, so its sources must hold up to a reviewer.

- **What needs a citation.** Every number, date, quotation, historical claim, named method (for example the ranked positional weight method), and named result (for example the bullwhip effect). A definition needs one when it follows a specific source. Your own worked examples and activities do not.
- **Which source.** Cite the primary source for a named method or result, plus a current textbook a student can actually read. Use peer-reviewed articles, scholarly books, standards, and government or professional-society publications. News, museum, and company pages are fine for stories, but back each story with a scholarly source when one exists. Never cite Wikipedia, a blog, or a vendor's marketing page.
- **Check before you cite.** Resolve every DOI and compare the title, first author, and year with the entry. For a book, confirm the edition, publisher, and year on the publisher's page or a library catalog. Read a web page before citing it and confirm it says what the text says. Never write a reference from memory alone. If a source cannot be confirmed, leave it out and flag the claim in your summary.
- **The claim must match the source.** If the page supports a narrower claim than the draft makes, narrow the text.
- **Entry format.** Keys are `firstauthorYEAR`, plus a short word when two would collide (`harris2020numpy`). Articles need journal, volume, pages, year, and a bare `doi` (no `https://doi.org/`). Books need edition, publisher, and year. Web sources are `@misc` with `url` and `urldate` (the day you last read the page). Cite the current edition of a textbook.
- **Every chapter ends with `## Further reading`**: annotated pointers that cover each main topic of the week, with at least two scholarly sources.
- **Run `python3 scripts/check_citations.py`** before committing. It fails on a missing key, an incomplete entry, a story or career box without a citation, or a chapter without scholarly sources. CI runs it on every pull request.

## Conventions

- File names: `chapters/week-XX.qmd`, `notebooks/weekXX_snake_case.ipynb`, `images/weekXX/`.
- Cross-references: `@sec-week-03`, `@fig-...`, `@tbl-...`.
- Colab URLs come from `colab:` in `_quarto.yml`. Don't hard-code GitHub URLs.
- Don't edit `lua/` or `styles/` unless the task is about the build or design.
- Learning games live in `games/<slug>/` as static HTML, CSS, and JavaScript with no build step. Follow `games/README.md` to add one, run `node --test "games/**/*.test.js"` before committing, and list the game in `games.qmd`.
