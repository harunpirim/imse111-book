#!/usr/bin/env python3
"""Check the book's citations. Standard library only.

Run from the repository root:

    python3 scripts/check_citations.py

Errors (exit code 1):
  - a citation key used in a .qmd file that is not in references.bib
  - a duplicate key, or an entry that is missing a required field
  - a DOI or urldate that is not well formed
  - a chapter with no "Further reading" section or fewer than two
    scholarly sources (books, journal articles, chapters, proceedings)
  - a story or career box in a drafted chapter with no citation

Warnings (exit code 0):
  - an entry in references.bib that no page cites
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "references.bib"
SCHOLARLY = {"article", "book", "incollection", "inproceedings", "inbook"}
MIN_SCHOLARLY_PER_CHAPTER = 2
CROSSREF_PREFIXES = ("sec-", "fig-", "tbl-", "eq-", "lst-", "thm-", "exm-", "exr-")


def parse_bib(text: str) -> tuple[dict[str, dict], list[str]]:
    """Return {key: {"type": ..., field: value}} and a list of duplicate keys."""
    text = re.sub(r"(?m)^\s*%.*$", "", text)
    entries: dict[str, dict] = {}
    duplicates: list[str] = []
    for match in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        kind, key = match.group(1).lower(), match.group(2)
        depth, i = 1, match.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[match.end() : i - 1]
        fields = {"type": kind}
        for field in re.finditer(r"(?m)^\s*(\w+)\s*=\s*", body):
            name, start = field.group(1).lower(), field.end()
            if body[start] == "{":
                level, j = 1, start + 1
                while j < len(body) and level:
                    level += {"{": 1, "}": -1}.get(body[j], 0)
                    j += 1
                fields[name] = body[start + 1 : j - 1].strip()
            else:
                fields[name] = body[start:].split(",")[0].strip().strip('"')
        if key in entries:
            duplicates.append(key)
        entries[key] = fields
    return entries, duplicates


def entry_problems(key: str, e: dict) -> list[str]:
    problems = []
    need = lambda *names: [n for n in names if not e.get(n)]  # noqa: E731
    if not (e.get("author") or e.get("editor")):
        problems.append("no author or editor")
    problems += [f"no {n}" for n in need("title")]
    kind = e["type"]
    if kind == "article":
        problems += [f"no {n}" for n in need("journal", "year")]
    elif kind == "book":
        problems += [f"no {n}" for n in need("publisher", "year")]
    elif kind in ("incollection", "inproceedings"):
        problems += [f"no {n}" for n in need("booktitle", "year")]
    elif kind == "techreport":
        problems += [f"no {n}" for n in need("institution", "year")]
        if not (e.get("doi") or e.get("url")):
            problems.append("no doi or url")
    elif kind == "misc":
        problems += [f"no {n}" for n in need("url", "urldate")]
    if e.get("url") and not e.get("doi") and not e.get("urldate") and kind != "book":
        problems.append("url without urldate")
    if e.get("doi") and not re.fullmatch(r"10\.\d{4,9}/\S+", e["doi"]):
        problems.append(f"malformed doi {e['doi']!r} (give the bare DOI, not a link)")
    if e.get("urldate") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", e["urldate"]):
        problems.append(f"urldate {e['urldate']!r} is not YYYY-MM-DD")
    if e.get("url") and not e["url"].startswith("https://"):
        problems.append("url is not https")
    return problems


def strip_code(text: str) -> str:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)  # YAML header
    text = re.sub(r"(?s)```.*?```", "", text)  # fenced code
    text = re.sub(r"`[^`\n]*`", "", text)  # inline code
    return re.sub(r"(?s)<!--.*?-->", "", text)  # comments


def cited_keys(text: str) -> list[str]:
    keys = re.findall(r"(?<![\w.@/])@([A-Za-z][\w:-]*(?:\.[\w:-]+)*)", strip_code(text))
    return [k for k in keys if not k.startswith(CROSSREF_PREFIXES)]


def boxes(text: str, cls: str) -> list[str]:
    """Bodies of ':::' divs with the given class."""
    return re.findall(r"(?ms)^::: *\{\." + cls + r"\b[^\n]*\n(.*?)^:::\s*$", text)


def main() -> int:
    entries, duplicates = parse_bib(BIB.read_text(encoding="utf-8"))
    errors: list[str] = [f"references.bib: duplicate key {k}" for k in duplicates]
    warnings: list[str] = []
    for key, entry in entries.items():
        errors += [f"references.bib: {key}: {p}" for p in entry_problems(key, entry)]

    pages = sorted(
        p
        for p in ROOT.rglob("*.qmd")
        if not {"_book", "templates", "drafts", ".quarto"} & set(p.relative_to(ROOT).parts)
    )
    used: set[str] = set()
    for page in pages:
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(ROOT).as_posix()
        keys = cited_keys(text)
        used.update(keys)
        errors += [f"{rel}: cites @{k}, which is not in references.bib" for k in sorted(set(keys) - set(entries))]

        if re.fullmatch(r"chapters/week-\d\d\.qmd", rel):
            scholarly = {k for k in keys if entries.get(k, {}).get("type") in SCHOLARLY}
            if not re.search(r"(?m)^## Further reading\s*$", text):
                errors.append(f"{rel}: no '## Further reading' section")
            if len(scholarly) < MIN_SCHOLARLY_PER_CHAPTER:
                errors.append(
                    f"{rel}: cites {len(scholarly)} scholarly sources, "
                    f"needs at least {MIN_SCHOLARLY_PER_CHAPTER}"
                )
            if "pill-planned" not in text:  # a drafted chapter
                for cls in ("story", "career"):
                    for body in boxes(text, cls):
                        if not cited_keys(body):
                            first = body.strip().splitlines()[0][:50] if body.strip() else ""
                            errors.append(f"{rel}: a {cls} box has no citation ('{first}...')")
            print(f"{rel}: {len(set(keys))} sources cited, {len(scholarly)} scholarly")

    warnings += [f"references.bib: {k} is never cited" for k in sorted(set(entries) - used)]

    for line in warnings:
        print("warning:", line)
    for line in errors:
        print("ERROR:", line)
    print(
        f"{len(entries)} entries, {len(used & set(entries))} cited, "
        f"{len(errors)} errors, {len(warnings)} warnings"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
