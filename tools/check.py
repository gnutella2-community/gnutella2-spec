"""Check the five synthetic frames, the historical root inventory, the pages
about names in a hit, the vendor codes and the client commits that the pages
under specifications/ cite.

Run from any directory: python3 -I tools/check.py [export.xml ...]
Each optional argument is a trusted, decompressed MediaWiki XML export. The
check then compares its main-space titles with the inventory. With the 2023
export, it also finds the first revisions on the pages about names in a hit.
"""
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1]
ROOTS = set("CRAWLA CRAWLR HAW KHL KHLA KHLR LNI PI PO PUSH Q2 QA QH2 QHT QKA QKR UPROC UPROD".split())
# Each page about names in a hit, with the path that its rows start with.
HIT_PAGES = {"file-in-hits": "/QH2/H", "host-offers-in-hits": "/QH2"}
REVISION = r"(\d+) of (\d{4}-\d\d-\d\d)"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def inventory():
    rows = (BASE / "identifiers/packets.md").read_text(encoding="utf-8").splitlines()
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    cited = sources.split("## Historical wiki pages")[1].split("\n## ")[0]
    keys = set(re.findall(r"^\| ([A-Z][A-Z0-9]*) \| ", cited, re.M))
    table = [line for line in rows if line.startswith("|")]
    check(table[:2] == ["| Path | Page in both exports | Source |", "|---|---|---|"], "table header")
    pages = {}
    for row in table[2:]:
        match = re.fullmatch(r"\| /([a-zA-Z0-9]{1,8}) \| (yes|absent) \| (\w+) \|", row)
        check(match, "row syntax")
        name, status, source = match.groups()
        check(name not in pages, "duplicate root")
        check(source in keys and source == (name if name in {"PI", "PO"} else "ROOTS"), "reference")
        pages[name] = status
    check(set(pages) == ROOTS, "root inventory")
    present = {k for k, v in pages.items() if v == "yes"}
    check(ROOTS - present == {"KHLR"}, "page coverage")
    return present


def hit_names():
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    cited = sources.split("## Historical wiki pages")[1].split("\n## ")[0]
    source = re.findall(r"^\| QH2 \| [^|\n]+ \| ([^|\n]+) \|$", cited, re.M)
    check(len(source) == 1, "QH2 source row")
    entries = [re.fullmatch(REVISION, entry) for entry in source[0].split(", ")]
    check(all(entries), "QH2 source revision syntax")
    catalogued = dict(entry.groups() for entry in entries)
    check(len(catalogued) == len(entries), "duplicate QH2 source revision")
    names = {}
    for slug, prefix in HIT_PAGES.items():
        rows = hit_table(slug, prefix)
        check(not names.keys() & rows.keys(), f"{slug} repeats a name of another page")
        names.update(rows)
    check({entry for pair in names.values() for entry in pair} == set(catalogued.items()), "revisions of names in hits differ from the QH2 source row")
    return names


def hit_table(slug, prefix):
    page = (BASE / f"identifiers/{slug}.md").read_text(encoding="utf-8")
    tables = re.findall(r"(?:^\|.*\n?)+", page, re.M)
    check(len(tables) == 1, f"one {slug} table")
    table = tables[0].splitlines()
    check(len(table) == sum("|" in line for line in page.splitlines()), f"table row outside the {slug} table")
    check(table[:2] == ["| Path | What it describes | First listed | First described | Source |", "|---|---|---|---|---|"], f"{slug} table header")
    check(len(table) > 2, f"{slug} table is empty")
    names = {}
    for row in table[2:]:
        match = re.fullmatch(rf"\| ({prefix}(?:/[a-zA-Z0-9]{{1,8}})+) \| [^|\s][^|]* \| {REVISION} \| {REVISION} \| QH2 \|", row)
        check(match, f"{slug} row syntax")
        path, listed, listed_on, described, described_on = match.groups()
        check(path not in names, f"duplicate name in the {slug} table")
        check(listed_on <= described_on, f"{path} described before it is listed")
        names[path] = ((listed, listed_on), (described, described_on))
    check(list(names) == sorted(names), f"{slug} rows out of order")
    return names


def is_heading_of(title, path):
    return bool(re.match(rf"/?{re.escape(path[1:])}(?![\w/])", title))


def find_hit_name(text, path):
    # Whether a revision of the wiki page lists a path, and describes it. This
    # knows the forms that the page uses: a "Children" list with the name or the
    # full path, a section headed by the path, and the sentence "The NAME child
    # ..." below the list.
    parent, _, name = path.rpartition("/")
    parts = re.split(r"^(=+) *(.+?) *=+ *$", re.sub(r"(?s)<!--.*?-->", "", text), flags=re.M)
    listed = described = False
    depth = None
    for marks, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        if depth is not None and len(marks) <= depth:
            depth = None
        if is_heading_of(title, parent):
            depth = len(marks)
        described |= is_heading_of(title, path)
        if depth is not None and len(marks) == depth + 1 and title == "Children":
            listed |= bool(re.search(rf"^\* *(?:{path}|{name}) - ", body, re.M))
            described |= bool(re.search(rf"^The ''{name}'' child \w", body, re.M))
    return listed, described


def decode(raw, level=0):
    # The fixtures contain at most one child and no parent payload.
    check(level <= 1 and raw, "fixture depth or missing frame")
    ctrl = raw[0]
    width = ctrl >> 6
    name_size = 1 + ((ctrl >> 3) & 7)
    check(width <= 1 and ctrl & 3 == 0, "outside fixture flags")
    name_start = 1 + width
    body_start = name_start + name_size
    size = int.from_bytes(raw[1:name_start], "little")
    check(body_start + size == len(raw), "frame size")
    name = raw[name_start:body_start].decode("ascii")
    check(re.fullmatch(r"[a-zA-Z0-9]{1,8}", name), "fixture name")
    body = raw[body_start:]
    if ctrl & 4:
        return {"name": name, "children": [decode(body, level + 1)], "payload": ""}
    return {"name": name, "payload": body.hex(" ").upper()}


def examples():
    docs = (BASE / "specifications/framing.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/framing.json").read_text(encoding="utf-8"))
    expected = {f"{kind}-{name}" for name in ("PI", "PO") for kind in ("F2", "F3")} | {"F4-X-A"}
    check(len(cases) == len(expected) and {v["id"] for v in cases} == expected, "fixture IDs")
    trees = {}
    for v in cases:
        key = v["id"]
        check(v["origin"] == "synthetic", key)
        raw = bytes.fromhex(v["hex"])
        check(raw.hex(" ").upper() == v["hex"] and "`" + v["hex"] + "`" in docs, "document bytes")
        tree = decode(raw)
        check(tree == v["tree"], key + " tree")
        if key == "F4-X-A":
            check(tree == {"name": "X", "payload": "", "children": [
                {"name": "A", "payload": "00 00 00 00"}]}, "illustrative tree")
            check("X" not in ROOTS, "illustrative name in historical inventory")
        else:
            kind, name = key.split("-")
            check(tree == {"name": name, "payload": ""}, key)
            check(raw[0] >> 6 == {"F2": 0, "F3": 1}[kind], "length width")
            check(any(line.startswith(f"| {kind} |") and f"| /{name} |" in line
                      and v["hex"] in line for line in docs.splitlines()), "document row")
        trees[key] = tree
    for name in ("PI", "PO"):
        check(trees["F2-" + name] == trees["F3-" + name], "equivalence")


def client_pins():
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    table = sources.split("## Client source code")[1].split("\n## ")[0]
    rows = re.findall(r"^\| ([A-Z0-9]+) \| .*\| `([0-9a-f]{40})` of ", table, re.M)
    pins = dict(rows)
    check(pins and len(pins) == len(rows), "client source table")
    return pins


def vendors():
    # A row of the first table is read at the commit pinned for its client, a
    # row of the second at another commit of that client. Whether the commit
    # holds the definition is for a reviewer: this script has no clone.
    pins = client_pins()
    page = (BASE / "identifiers/vendors.md").read_text(encoding="utf-8")
    symbols = r"`[^`|]+`, `[^`|]+`(?: and `[^`|]+`)*"
    rows, tabled = set(), 0
    for heading, pinned in (("## Codes at the catalogued commits", True), ("## Codes at earlier commits", False)):
        check(page.count(heading + "\n") == 1, "vendor section")
        section = page.split(heading + "\n")[1].split("\n## ")[0]
        tables = re.findall(r"(?:^\|.*\n?)+", section, re.M)
        check(len(tables) == 1, "one vendor table in a section")
        table = tables[0].splitlines()
        check(table[:2] == ["| Code | Source | Definition | Writer of `/LNI/V` |", "|---|---|---|---|"], "vendor table header")
        check(len(table) > 2, "vendor table is empty")
        tabled += len(table)
        listed = []
        for row in table[2:]:
            match = re.fullmatch(rf"\| ([A-Z0-9]{{4}}) \| ([A-Z0-9]+), commit `([0-9a-f]{{40}})` \| {symbols} \| {symbols} \|", row)
            check(match, "vendor row syntax")
            code, key, commit = match.groups()
            check(key in pins, "vendor row without a catalogued client")
            check((commit == pins[key]) == pinned, "vendor row in the wrong table for its commit")
            listed.append((code, key))
        check(listed == sorted(listed), "vendor rows out of order")
        check(len(set(listed)) == len(listed) and not rows & set(listed), "duplicate vendor row")
        rows |= set(listed)
    check(tabled == sum("|" in line for line in page.splitlines()), "table row outside the vendor tables")
    cited = re.findall(r"\b([A-Z0-9]+), commit `[0-9a-f]{40}`", page)
    check(len(cited) == len(re.findall(r"\bcommit `", page)) == len(re.findall(r"[0-9a-f]{12,}", page)), "vendor citation form")
    check(set(cited) <= set(pins), "vendor citation without a catalogued client")
    return len({code for code, _ in rows})


def citations():
    # A commit is cited as "KEY, commit `<full hash>`", with the client key of
    # the catalogue and the commit pinned for it. A source claim cites one or
    # names the claims whose commits it uses.
    pins = client_pins()
    count = 0
    for page in sorted((BASE / "specifications").rglob("*.md")):
        for line in page.read_text(encoding="utf-8").splitlines():
            for token in re.findall(r"`([0-9a-fA-F]{7,})`", line) + re.findall(r"\bcommit\s+([^\s,.;]+)", line):
                check(re.fullmatch(r"`?[0-9a-f]{40}`?", token), "abbreviated or uppercase commit")
            check(not re.search(r"\b(?=[0-9a-fA-F]*[A-F])[0-9a-fA-F]{40}\b", line), "uppercase commit")
            cited = re.findall(r"\b[0-9a-f]{40}\b", line)
            paired = re.findall(r"\b([A-Z0-9]+), commit `([0-9a-f]{40})`", line)
            check(len(paired) == len(cited), "commit without its client key")
            check(all(pins.get(key) == commit for key, commit in paired), "commit not pinned for its client")
            cells = line.split(" | ")
            if line.startswith("| ") and len(cells) >= 3 and cells[-1].startswith("Source"):
                count += 1
                check(any(re.search(rf"\b{key}\b", line) for key in pins), "source row without a client key")
                check(cited or "at the commits of" in line, "source row without a commit")
    check(count, "source claims")
    return count


def compare(path, expected):
    found = set()
    for _, page in ET.iterparse(path, events=("end",)):
        if page.tag.split("}")[-1] != "page":
            continue
        title = page.findtext("{*}title")
        if page.findtext("{*}ns") in (None, "0") and title in ROOTS:
            found.add(title)
        page.clear()
    print(f"{len(found)}/{len(ROOTS)} matching titles. Missing:", sorted(ROOTS - found))
    check(found == expected, "XML title set differs from inventory")


def compare_hit_names(path, names):
    revisions = {}
    namespaced = False
    for _, page in ET.iterparse(path, events=("end",)):
        if page.tag.split("}")[-1] != "page":
            continue
        if page.findtext("{*}title") == "QH2":
            # Only the 2023 export gives a page its namespace.
            namespaced |= page.find("{*}ns") is not None
            for rev in page.findall("{*}revision"):
                revisions[rev.findtext("{*}id")] = (rev.findtext("{*}timestamp"), rev.findtext("{*}text") or "")
        page.clear()
    if not namespaced:
        print("names in hits not compared: this is not the 2023 export")
        return
    ordered = sorted((stamp, int(number), text) for number, (stamp, text) in revisions.items())
    for name, expected in names.items():
        for index, label in enumerate(("listed", "described")):
            first = next(((str(number), stamp[:10]) for stamp, number, text in ordered if find_hit_name(text, name)[index]), None)
            check(first == expected[index], f"{name} first {label} in {first}")
    print("names in hits: first revisions found again")


if __name__ == "__main__":
    titles = inventory()
    names = hit_names()
    examples()
    codes = vendors()
    cited = citations()
    print(f"{len(ROOTS)} listed roots, {len(titles)} page entries, names in hits, 5 synthetic vectors, 2 equivalent pairs, {codes} vendor codes, {cited} source claims OK")
    for filename in sys.argv[1:]:
        compare(filename, titles)
        compare_hit_names(filename, names)
