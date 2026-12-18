"""Check the five synthetic frames, the historical root inventory and the
client commits that the pages under specifications/ cite.

Run from any directory: python3 -I tools/check.py [export.xml ...]
Each optional argument is a trusted, decompressed MediaWiki XML export. The
check then compares its main-space titles with the inventory.
"""
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1]
ROOTS = set("CRAWLA CRAWLR HAW KHL KHLA KHLR LNI PI PO PUSH Q2 QA QH2 QHT QKA QKR UPROC UPROD".split())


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


def citations():
    # A commit is cited as "KEY, commit `<full hash>`", with the client key of
    # the catalogue and the commit pinned for it. A source claim cites one or
    # names the claims whose commits it uses.
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    table = sources.split("## Client source code")[1].split("\n## ")[0]
    rows = re.findall(r"^\| ([A-Z0-9]+) \| .*\| `([0-9a-f]{40})` of ", table, re.M)
    pins = dict(rows)
    check(pins and len(pins) == len(rows), "client source table")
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


if __name__ == "__main__":
    titles = inventory()
    examples()
    cited = citations()
    print(f"{len(ROOTS)} listed roots, {len(titles)} page entries, 5 synthetic vectors, 2 equivalent pairs, {cited} source claims OK")
    for filename in sys.argv[1:]:
        compare(filename, titles)
