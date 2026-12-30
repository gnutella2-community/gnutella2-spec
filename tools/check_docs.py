"""Check the Markdown pages: relative links, anchors, site hazards, the menu and the header.

Run from any directory: python3 -I tools/check_docs.py
A relative link must point at a file of this repository. An anchor must match
a heading of the target page. No page may hold a Liquid delimiter, because the
site generator would run it as a template.

Only inline links of the form [text](target) are accepted. A link with a
title, an angle-bracket target, a reference-style link or an HTML anchor is
reported, because this check cannot follow it. A link to a directory or a
target that starts at the repository root is reported as missing. Anchors
follow the rule GitHub uses for plain headings.

A claim is declared in the first cell of a table row under the heading ID or
Claim, or in bold with a full stop at the start of a list item or a paragraph.
Another way is reported, because the site would give the claim no anchor. So is a
second declaration of an identifier on a page, except in the next row of the same
table. A link to a section whose text is an identifier, such as P2, framing#F2 or
E1 to E3, must point at the page that declares it: the site sends it to the claim. A name
before the # must be the name of that page.

A table row must start in the first column, because tools/check.py reads the rows
that do.

The menu of the site, _data/navigation.yml, must name each page once and nothing
else. The section The protocol of README.md must list the same pages about the protocol,
in the same order. The files in NOT_IN_MENU are not pages of the site. The label in the header
of the site must open the status line of README.md.
"""
from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parents[1]
SKIPPED_DIRS = {"_site", "_claims", "_claims_site", "node_modules"}
MENU = BASE / "_data" / "navigation.yml"
NOT_IN_MENU = {"AGENTS.md", "CLAUDE.md"}
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[`~]*[ \t]*$", re.M | re.S)
CODE = re.compile(r"(`+).+?\1")
LINK = re.compile(r"\]\(([^)\n]*)\)")
UNSUPPORTED = re.compile(r"^\[[^\]\n]+\]:[ \t]|<a[ \t][^>]*href", re.M | re.I)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*$", re.M)
SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:", re.I)
INDENTED_ROW = re.compile(r"^[ \t]+\|", re.M)
LIQUID = re.compile(r"\{\{|\{%")
# G2 and Q2 are names, not identifiers.
IDENTIFIER = re.compile(r"(?!(?:G2|Q2)\b)[A-Z][1-9][0-9]{0,2}")
CLAIM_HEADINGS = {"ID", "Claim"}
CLAIM_ITEM = re.compile(rf"\s*([-*+] +|[0-9]+\. +)?\*\*({IDENTIFIER.pattern})\.\*\*(?: |$)")
# An identifier that opens a line in a form that the site does not read.
OTHER_CLAIM = re.compile(r"\s*(?:[-*+] +|[0-9]+\. +|#+ +|> *)*"
                         r"(?:[*_]{1,3}((?!(?:G2|Q2)\b)[A-Z]-?[0-9]+)[.:)*_]"
                         r"|((?!(?:G2|Q2)\b)[A-Z][0-9]+)(?:[.:)] |[.:)]?$))")
CLAIM_LINK = re.compile(rf"\[(?:([^\]#]*)#)?({IDENTIFIER.pattern})(?: to ({IDENTIFIER.pattern}))?\]\(([^)#\s]*)#[^)\s]*\)")
MENU_ENTRY = re.compile(r"^ +- +(.+?) *$", re.M)
LAYOUT = BASE / "_layouts" / "default.html"
LABEL = re.compile(r'class="status">([^<]*)<')


def pages():
    for path in sorted(BASE.rglob("*.md")):
        parts = path.relative_to(BASE).parts
        if not any(part.startswith(".") or part in SKIPPED_DIRS for part in parts):
            yield path


def anchors(text):
    # The rule GitHub uses: lower case, drop punctuation, spaces to hyphens.
    seen, found = {}, set()
    for title in HEADING.findall(FENCE.sub("", text)):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title).replace("`", "")
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        found.add(slug if count == 0 else f"{slug}-{count}")
    return found


def claims(text):
    """Return the identifiers that a page declares, and the problems found."""
    declared, failures = [], []

    def declare(identifier):
        if identifier in declared:
            failures.append(f"declares {identifier} twice")
        declared.append(identifier)

    heading, above, before = None, None, ""
    for line in FENCE.sub("", text).splitlines():
        if line.startswith("|"):
            cell = line.strip().strip("|").split("|")[0].strip()
            if not before.startswith("|"):
                heading, above = cell, None
                if "ID" in [other.strip() for other in line.strip().strip("|").split("|")[1:]]:
                    failures.append("has a table whose heading ID is not the first")
            elif cell and set(cell) <= set(":-"):
                if ":" in cell and heading in CLAIM_HEADINGS:
                    failures.append(f"aligns the column {heading}, which gives its claims no anchor")
            else:
                if heading not in CLAIM_HEADINGS:
                    if IDENTIFIER.fullmatch(cell.strip("*_`.")):
                        failures.append(f"has {cell} in a table whose first heading is not ID or Claim")
                elif not IDENTIFIER.fullmatch(cell):
                    failures.append(f"has a row under {heading} with no identifier: {cell}")
                elif cell != above:
                    declare(cell)
                above = cell
        elif (item := CLAIM_ITEM.match(line)) and (item[1] or not before.strip()):
            declare(item[2])
        elif other := OTHER_CLAIM.match(line):
            failures.append(f"declares {other[1] or other[2]} in a form that gives it no anchor")
        before = line
    return set(declared), failures


def problems(page, text):
    if LIQUID.search(text):
        yield "holds a Liquid delimiter"
    prose = CODE.sub("", FENCE.sub("", text))
    if INDENTED_ROW.search(prose):
        yield "holds an indented table row, which check.py would not read"
    if UNSUPPORTED.search(prose):
        yield "holds a reference-style link or an HTML anchor"
    yield from claims(text)[1]
    for label, first, last, path in CLAIM_LINK.findall(prose):
        file = (page.parent / path).resolve() if path else page
        if label and label != file.stem:
            yield f"link to a claim of another page than its text says: {label}#{first}, {path or page.name}"
        if SCHEME.match(path) or not file.is_file():
            continue
        declared = claims(file.read_text(encoding="utf-8") if path else text)[0]
        for identifier in sorted({first, last or first} - declared):
            yield f"link to a claim that the page does not declare: {path or page.name}, {identifier}"
    for target in LINK.findall(prose):
        if not target or target.startswith("<") or re.search(r"\s", target):
            yield f"link form that this check cannot follow: {target}"
            continue
        if SCHEME.match(target):
            continue
        path, _, anchor = target.partition("#")
        file = (page.parent / path).resolve() if path else page
        if BASE not in file.parents or not file.is_file():
            yield f"link to a missing file: {target}"
        elif anchor and file.suffix == ".md" and anchor not in anchors(file.read_text(encoding="utf-8")):
            yield f"link to a missing heading: {target}"


def menu_problems():
    entries = MENU_ENTRY.findall(MENU.read_text(encoding="utf-8"))
    expected = {page.relative_to(BASE).as_posix() for page in pages()} - NOT_IN_MENU
    for entry in sorted(set(entries)):
        if entries.count(entry) > 1:
            yield f"names a page twice: {entry}"
    protocol = re.search(r"\n## The protocol\n((?:(?!\n## ).)*?)\n### Tests\n", (BASE / "README.md").read_text(encoding="utf-8"), re.S)
    listed = re.findall(r"^- \[[^\]]+\]\(([^)#]+)[^)]*\)", protocol[1], re.M) if protocol else []
    if listed != [entry for entry in entries if entry.startswith(("specifications/", "identifiers/"))]:
        yield "has the pages of the protocol in another order than README.md, or not the same pages"
    for entry in sorted(set(entries) - expected):
        yield f"names a page that does not exist: {entry}"
    for page in sorted(expected - set(entries)):
        yield f"does not name this page: {page}"


def label_problems():
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    labels = LABEL.findall(LAYOUT.read_text(encoding="utf-8"))
    if len(labels) != 1:
        yield f"holds {len(labels)} status labels, not one"
    for label in labels:
        if f"**Status.** {label}." not in readme:
            yield f"the header says '{label}', and the status line of README.md does not"


if __name__ == "__main__":
    failures = [f"{page.relative_to(BASE)}: {problem}"
                for page in pages()
                for problem in problems(page, page.read_text(encoding="utf-8"))]
    failures += [f"{MENU.relative_to(BASE)}: {problem}" for problem in menu_problems()]
    failures += [f"{LAYOUT.relative_to(BASE)}: {problem}" for problem in label_problems()]
    print("\n".join(failures) or f"{len(list(pages()))} pages OK")
    sys.exit(1 if failures else 0)
