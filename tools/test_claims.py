"""Test the anchors of claims, on a small site built with the layout of this one.

1. python3 -I tools/test_claims.py write <folder>
2. Build the folder with the site generator.
3. python3 -I tools/test_claims.py check <built folder>

The examples come from specifications/framing.md, or name no packet at all.
"""
from pathlib import Path
import re
import shutil
import sys
import tempfile

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "tools"))
import check_docs  # noqa: E402
import check_site  # noqa: E402

PAGES = {
    "README.md": """# Start

A claim of another page, before its own page: [other#F2](other.md#a-table).
Two of them: [other#F3 to F2](other.md#a-table).
""",
    # F2 is cited before its declaration, more than once, and has two rows.
    "claims.md": """# Claims

The forms are F2 and F3 (F2). See [F2](#a-table) and [E1 to E3](#a-table), then [the table](#a-table).

**P1.** A claim in a paragraph.

See [F2 to compare the forms](#a-table).

P1 opens this paragraph and declares nothing. SHA1, G2 and `H2` are not claims.

## A table

| Claim | Length field | Name | Synthetic bytes |
|---|---|---|---|
| F2 | Omitted | /PI | `08 50 49` |
| F2 | Omitted | /PO | `08 50 4F` |
| F3 | One zero octet | /PI | `48 00 50 49` |
| E1 | One claim | F2 | **F2.** |
| E2 | Moved to [other#F3](other.md#a-table) | | |
| E3 | One claim | | |

## A list

- **H1.** A claim in a list.
- **H10.** Its number has two digits.
- **Never zero.** Not a claim.
- **G2.x** Not a claim. **H3.** Not one either.
- An item with a list:
  - **H4.** A claim in a nested list.

1. **S1.** A claim in a numbered list.

   It has a second paragraph.

## Other tables

| Key | Page |
|---|---|
| GWC2 | F2 |
| G2 | A name |
| B1 | Under another heading |

The name [Q2](other.md#a-table) is not a claim. [F2](https://example.org/page#part) is on another site.
""",
    # The same identifiers as on the page above. F3 comes before F2: its place moved.
    "other.md": """# Other

## A table

| ID | Claim |
|---|---|
| F3 | Another claim. |
| F2 | It cites F3. |
""",
    "wrong.md": """# Wrong

## Collision
{: #F2}

| ID | Claim |
|---|---|
| F2 | The heading has this anchor. |

A claim that the other page does not have: [F9](other.md#a-table).
""",
}

# The layout links to these two.
PAGES |= {"CONTRIBUTING.md": "# Contributing\n", "LICENSES/README.md": "# Licences\n"}

# Every anchor of a claim, in the order of the page.
ANCHORS = {
    "index.html": [],
    "claims.html": ["P1", "F2", "F3", "E1", "E2", "E3", "H1", "H10", "H4", "S1"],
    "other.html": ["F3", "F2"],
    "wrong.html": ["F2", "F2"],
}

# Pieces of the built pages.
HOLDS = {
    "index.html": ['<a href="/gnutella2-spec/other.html#F2">other#F2</a>', '<a href="/gnutella2-spec/other.html#F3">other#F3 to F2</a>'],
    "claims.html": [
        '<p id="P1"><strong><a class="claim" href="#P1">P1.</a></strong> A claim',
        "<p>P1 opens this paragraph",
        "The forms are F2 and F3 (F2).",
        '<a href="#F2">F2</a>', '<a href="#E1">E1 to E3</a>', '<a href="#a-table">the table</a>',
        '<a href="#a-table">F2 to compare the forms</a>',
        '<td><a class="claim" href="#F2">F2</a></td>\n      <td>Omitted</td>\n      <td>/PI</td>',
        '<tr class="same">\n      <td><a class="claim" href="#F2">F2</a></td>',
        '<a href="/gnutella2-spec/other.html#F3">other#F3</a>',
        '<li id="H1">', "<li><strong>Never zero.</strong>", "<li><strong>G2.x</strong>", "<strong>H3.</strong> Not one",
        "<td>F2</td>", "<td><strong>F2.</strong></td>", "<td>GWC2</td>", "<td>G2</td>", "<td>B1</td>", '<a href="https://example.org/page#part">F2</a>',
        '<a href="/gnutella2-spec/other.html#a-table">Q2</a>',
    ],
}

WRONG = [
    "/gnutella2-spec/wrong.html: has the anchor F2 more than once",
    "/gnutella2-spec/wrong.html: links to a missing anchor: /gnutella2-spec/other.html#F9",
]

# A change to the built page claims.html, and what check_site.py must report.
CHANGES = [
    ('<tr id="F2">', "<tr>", "the anchor of the claim F2 is missing or misplaced"),
    ('<tr class="same">', '<tr id="F2">', "has the anchor F2 more than once"),
    ('<li id="H1">', '<li id="h1">', "the anchor of the claim H1 is missing or misplaced"),
    ('<a class="claim" href="#E1">E1</a>', "E1", "the claim E1 has no link to itself"),
    ("<h2 ", '<h2 id="F9"></h2><h2 ', "the anchor F9 belongs to no claim"),
    ("other.html#F3", "other.html#f3", "links to a missing anchor: /gnutella2-spec/other.html#f3"),
    ("/gnutella2-spec/other.html#F3", "missing.html#F3", "links to a missing file: missing.html#F3"),
    ("/gnutella2-spec/other.html#F3", "index.html#absent", "links to a missing anchor: index.html#absent"),
    ("https://example.org/page#part", check_site.HOST + "/gnutella2-spec/x.html#F2", "links to a missing file: https:"),
]

TABLE = "| ID | Claim |\n|---|---|\n"
# Markdown, the identifiers that it declares, and the number of problems.
SOURCES = [
    ("**P1.** Text", {"P1"}, 0),
    ("- **H1.** Text\n- **H2.** Text", {"H1", "H2"}, 0),
    (TABLE + "| F2 | a |\n| F2 | b |\n| F3 | c |", {"F2", "F3"}, 0),
    ("Text on F2, F2 and (H1).\n\nF2 and F3 differ.\n\nG2 is a name.", set(), 0),
    ("```\n- H1. In a code block\n```", set(), 0),
    ("| Key | Page |\n|---|---|\n| GWC2 | F2 |", set(), 0),
    (TABLE + "| F2 | a |\n| F3 | b |\n| F2 | c |", {"F2", "F3"}, 1),
    (TABLE + "| F2 | a |\n\nText\n\n" + TABLE + "| F2 | b |", {"F2"}, 1),
    (TABLE + "| F2 | a |\n\n- **F2.** b", {"F2"}, 1),
    (TABLE + "| Q2 | a |", set(), 1),
    ("- **G2.** Text\n\n**G2** and Q2: names", set(), 0),
    (TABLE + "| f2 | a |", set(), 1),
    (TABLE + "|  | a |", set(), 1),
    ("| Key | Page |\n|---|---|\n| F2 | a |", set(), 1),
    ("| Name | ID |\n|---|---|\n| a | F2 |", set(), 1),
    ("| ID | Claim |\n|:---|---|\n| F2 | a |", {"F2"}, 1),
    ("- Text\n  - **F3.** Text\n\n    **F4.** Text", {"F3", "F4"}, 0),
    ("`F2` and `F3` differ.\n\n- `H2` is a name.\n- **F2 and F3** differ.", set(), 0),
    ("- **F2. All in bold**", set(), 1),
    ("- *F2.* Text", set(), 1),
    ("- **F-1.** Text", set(), 1),
    ("- **F0.** Text", set(), 1),
    ("- **F1000.** Text", set(), 1),
    ("- **F999.** Text", {"F999"}, 0),
    ("- **F2** Text", set(), 1),
    ("- **F2:** Text", set(), 1),
    ("- F2. Text", set(), 1),
    ("## F2. Title", set(), 1),
    ("Text\n**F2.** Text", set(), 1),
]


def write(folder, pages=PAGES):
    folder.mkdir(parents=True)
    for name in ("_layouts", "_includes"):
        shutil.copytree(BASE / name, folder / name)
    shutil.copy(BASE / "_config.yml", folder)
    (folder / "_data").mkdir()
    menu = "- title: Test\n  pages:\n" + "".join(f"    - {name}\n" for name in pages)
    (folder / "_data" / "navigation.yml").write_text(menu, encoding="utf-8")
    for name, text in pages.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")


def problems(site):
    for name, expected in ANCHORS.items():
        text = (site / name).read_text(encoding="utf-8")
        found = re.findall(r' id="([A-Z][0-9]+)"', text)
        if found != expected:
            yield f"{name}: has the anchors {found}, not {expected}"
        for piece in HOLDS.get(name, []):
            if piece not in text:
                yield f"{name}: does not hold {piece}"
    found = list(check_site.problems(site))
    if found != WRONG:
        yield f"check_site.py reports {found}"
    for old, new, report in CHANGES:
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(shutil.copytree(site, Path(folder) / "site"))
            text = (copy / "claims.html").read_text(encoding="utf-8")
            (copy / "claims.html").write_text(text.replace(old, new, 1), encoding="utf-8")
            found = [problem for problem in check_site.problems(copy) if problem not in WRONG]
        if not any(report in problem for problem in found):
            yield f"check_site.py does not report {report!r} after {old!r} became {new!r}: {found}"
    for text, declared, count in SOURCES:
        result, failures = check_docs.claims(text)
        if result != declared or len(failures) != count:
            yield f"check_docs.py reads {text!r} as {result}, with {failures}"
    # Links from a page beside framing.md, which declares E1 and E3 but no F9 and no E99.
    for text, missing in [("F9", "F9"), ("framing#F9", "F9"), ("E1 to E99", "E99"), ("E1 to E3", None)]:
        source = f"[{text}](framing.md#what-the-inspected-writers-produce)"
        found = list(check_docs.problems(BASE / "specifications" / "test.md", source))
        expected = [f"link to a claim that the page does not declare: framing.md, {missing}"] if missing else []
        if found != expected:
            yield f"check_docs.py reads {source} with {found}"


if __name__ == "__main__":
    if sys.argv[1] == "write":
        write(Path(sys.argv[2]))
        sys.exit()
    failures = list(problems(Path(sys.argv[2])))
    print("\n".join(failures) or "claims OK")
    sys.exit(1 if failures else 0)
