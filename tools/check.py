"""Check the fixtures, the registries and the citations of this reference.

Run from any directory: python3 -I tools/check.py [export.xml ...]
Each optional argument is a trusted, decompressed MediaWiki XML export. The
script makes no network connection and says nothing about any client.

Without an export it checks:
- the page on the header of a UDP datagram: the script builds the bytes of the three
  examples from their fields and compares them with the file and the page
- the page on the structure of a packet: the script builds the bytes of the examples
  from their trees, or from the size of the payload, and compares them with the fixtures
  and the page, and each claim about the wiki cites a catalogued revision
- the page on common data types: the script builds the bytes of each value and compares
  them with the fixtures and the page, and each claim about the wiki cites the catalogued
  revision
- the page on routes: the two routes of the example agree with the GUIDs of the first
  search and of the push, the limits on forwarding are the three of the wiki, and each
  claim about the wiki cites the expected source at a catalogued revision
- the page on roles: each claim about the wiki cites the expected source and revision
- the page on searching: the script builds the bytes of the packets from their
  trees and compares them with the fixtures and the page, the names in the examples
  are in the page's tables, the hash that is sought is that of the query hit, and each
  claim about the wiki cites a catalogued revision
- the page on asking for hubs: the script builds the bytes of the two packets and
  compares them with the fixtures and the page, the names in the examples are in the
  page's tables, the request has the inferred form, both examples have the same
  identifier of 16 bytes, and each claim about the
  wiki cites the catalogued revision
- the pages on query hits and on /PUSH: the script builds the bytes of each example and
  compares them with the fixture and the page, and each claim about the wiki cites a
  catalogued revision
- the examples of a query, a query hit and a /PUSH: the hit answers the query, and the
  push goes to the node of the hit and gives the address in the query
- the page on query hash tables: the script builds the bytes of both examples, compares
  them with the fixtures and the page, decompresses the patch, and compares its bits
  with the word hashes of the strings on the page.
- the page on /LNI and /KHL: the script builds the bytes of both examples and compares
  them with the fixtures and the page, and each claim about the wiki cites a catalogued
  revision
- the page on ping and pong: the fixtures decode to their trees and match the page, the
  tables of names and of writers hold the same paths, and the claims about the wiki
  cite the catalogued revisions
- the page on names inside a /KHL: the fixtures decode to their trees and match
  the page, the tables of names and of writers hold the same paths, and its
  claims about the wiki cite the catalogued revision
- the page on the TLS child: the fixture decodes to its tree and matches the page,
  its tables of payloads and of writers hold the same paths with an empty payload,
  and each claim about the wiki names its path and cites the section and a
  catalogued revision
- the index of root packets: it has each name of the wiki templates, and the names of the pages on
  browsing and on chatting
- the pages under specifications/: each claim in a column Claims has a row on the same page
- the page on connections: the fixture of /CLOSE decodes to its tree, has no children and matches
  the page, and its payload is the reason that the page gives
- the example of an exchange with a GWebCache: the form of the request and of each line, and that
  the first candidate is the hub in the example of a TCP connection
- the example of a compressed connection: one decompressor gives the three packets of the
  fixture, two of which are those of the first search, and each part ends with a sync flush
- the page on metadata: the script builds the bytes of the query and of the result, compares
  the sizes and the documents with the page, applies the rules to each row of criteria, and
  checks that each claim about the wiki cites the expected source and revision
- the pages on advertising a hub, on user profiles and on the crawler: the script builds the
  bytes of each example and compares them with the fixtures and the page, the names in the
  examples are in the tables of the page, and each claim about the wiki cites a catalogued
  revision
- the pages on browsing and on chatting: the script builds the bytes of each example and compares
  them with the fixtures and the page, the names in the examples are in the tables of the page,
  the album and the folder hold the same file, the chat has the GUID of the profile on its page,
  which is that of the query hit, and each
  claim about the wiki cites the catalogued revision
- the headers for other sources on the page on downloads: each example has the form of its row
- the example with three sources on the same page: the requests stay inside the ranges of each source, and
  the bytes that arrive are the whole file, each of them once
- the example of a download: the hash, the size and the address are those of the query hit, the
  answer has the requested range, X-Queue has the keys of the page's table, and each claim about
  the wiki cites the expected source and revision
- the page on tree hashes: the script computes the test values and the tree of the example with
  Tiger, reads the two records of the fixture, and compares the hashes, the document, the headers
  and the sizes with the page
- the hash in /QH2/H/URN: the table holds the strings and hash sizes that the
  script expects, and the two fixtures decode to their trees, start with their
  string, have the length that the hash sizes give and match the page
- the names that clients add to a query hit: the claim that the wiki page does not have
  them gives the same names as the table
- the word hash page: the script implements the steps and compares its results
  with the vectors in the file and on the page, and the wiki revisions that the
  page cites match the source catalogue
- the example of a first search: the script builds the bytes of the five packets, compares
  them with the fixtures and the page, and compares the packets with those of the pages on
  searching and on query hits
- the root inventory: the names, the form of the rows and their source keys
- the index of names: it holds the names in the tables of the pages under specifications/
  and identifiers/, each with a link to its table, and no other
- that README.md says that all root packets of the inventory have a page, and that they do
- the archive page of names in a hit: the form and the order of the rows, that it has
  the names in the tables of the page on query hits, and that it cites the revisions of
  the source catalogue
- the programs that the wiki names: the form and the order of the rows, and the revisions
  that they cite against the source catalogue. This does not show that a revision belongs
  to its name
- the vendor codes: the form and the order of the rows, the client keys, and that
  a row of the first table cites the pinned commit and a row of the second table
  another one
- the tables of writers (uptime, names inside a ping and a pong, names inside a /KHL, the
  TLS child): the form and the order of the rows, the names of the clients, the pinned
  commits and the cited revisions
- the pages under specifications/: the client keys and the pinned commits in the
  source rows

With any export it compares the main-space titles with the root inventory.

With the 2023 export it also checks:
- the first revisions on the archive page of names in a hit, on the uptime page
  and on the page of the TLS child, and the catalogued revisions of the wiki
  page LNI
- that the cited revision of the wiki page QH2 gives the strings and the hash
  sizes that the page on query hits gives for /QH2/H/URN
- that the tables of the page on query hits hold every name that the cited revision of the
  wiki page QH2 lists, and no other, and that no revision holds a name that clients add
- that the cited revisions of the wiki pages PI and PO list and describe the names
  that the page attributes to them, and that no revision holds the other names
- that the cited revision of the wiki page KHL lists the names that the page
  attributes to it, each with a section under the heading that the page gives
- that the cited revisions of the wiki pages Q2, QKR, QKA and QA list the names in the
  tables of the page on searching, and no others
- that the cited revision of the wiki page KHLA lists the names in the tables of the
  page on asking for hubs, and no others
- that the cited revision of the wiki page PUSH lists /PUSH/TLS and names the child /?/TO
- that the wiki page QHT has the fields of a reset and of a patch in the order and with
  the sizes that the page on query hash tables gives
- that the wiki pages LNI and KHL list the children in the tables of the page on the two
  packets, in the same order, and that the revision of the hub cache page exists
- that the wiki pages HAW, UPROC, UPROD, CRAWLR and CRAWLA list the names in the tables of
  the pages on these packets, in the same order, and that the cited revisions exist
- the revisions that the word hash page cites, with the multiplier in the section
  of each
- each name and its revisions on the page of programs that the wiki names
- that the wiki page Browse Host links to /QH2, /VF and /PF and to no other packet, and that
  the cited revision exists

A reviewer checks the definitions, the writers and the other commits against
the client's source.
"""
from datetime import datetime, timezone
import base64
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import uuid
import xml.etree.ElementTree as ET
import unicodedata
import zlib

BASE = Path(__file__).resolve().parents[1]
ROOTS = set("CRAWLA CRAWLR HAW KHL KHLA KHLR LNI PI PO PUSH Q2 QA QH2 QHT QKA QKR UPROC UPROD".split())
# The sections that hold a table, for the pages with more than one or with the
# names first.
HIT_SECTIONS = {"khl": ["Names", "What the inspected writers put in them", "Examples"], "tls": ["Payload", "What the inspected writers put in it", "Example"]}
# The names inside a ping and a pong: those that the wiki pages PI and PO list,
# and those that these pages do not hold.
PING_LISTED = ("/PI/RELAY", "/PI/UDP", "/PO/RELAY")
PING_UNLISTED = ("/PI/CR", "/PI/IDENT", "/PI/TFW", "/PO/CA", "/PO/CH")
# The clients that the table of writers cites for each name.
PING_CLIENTS = {
    "/PI/CR": ["GNUCDNA"],
    "/PI/IDENT": ["GNUCDNA"],
    "/PI/RELAY": ["GNUCDNA"],
    "/PI/TFW": ["GNUCDNA", "QUAZAA"],
    "/PI/UDP": ["GNUCDNA", "QUAZAA"],
    "/PO/CA": ["GNUCDNA"],
    "/PO/CH": ["GNUCDNA"],
    "/PO/RELAY": ["GNUCDNA"],
}
# The children of each example, in order.
PING_EXAMPLES = (["/PI/UDP"], ["/PI/UDP", "/PI/RELAY"])
# The names on the page about /KHL: the wiki heading, the claim about the wiki and
# the clients that the table of writers cites.
KHL_NAMES = {
    "/KHL/CH": ("Cached Hub", "H3", ["GNUCDNA", "QUAZAA", "SHAREAZA"]),
    "/KHL/CH/GU": ("GUID", "H4", ["GNUCDNA"]),
    "/KHL/CH/HS": ("Hub Status", "H4", ["GNUCDNA"]),
    "/KHL/CH/LS": ("Library Statistics", "H4", ["GNUCDNA"]),
    "/KHL/CH/V": ("Vendor Code", "H4", ["GNUCDNA", "SHAREAZA"]),
    "/KHL/NH": ("Neighbouring Hub", "H3", ["GNUCDNA", "QUAZAA", "SHAREAZA"]),
    "/KHL/NH/GU": ("GUID", "H4", ["GNUCDNA"]),
    "/KHL/NH/HS": ("Hub Status", "H4", ["GNUCDNA", "SHAREAZA"]),
    "/KHL/NH/LS": ("Library Statistics", "H4", ["GNUCDNA"]),
    "/KHL/NH/V": ("Vendor Code", "H4", ["GNUCDNA", "SHAREAZA"]),
    "/KHL/TS": ("Timestamp", "H2", ["GNUCDNA", "QUAZAA", "SHAREAZA"]),
}
# The address 192.0.2.1 with port 6346.
EXAMPLE_HOST = bytes([192, 0, 2, 1]) + (6346).to_bytes(2, "little")
# The payload of each example, in order.
KHL_EXAMPLES = {
    "/KHL/TS": (1767225600).to_bytes(4, "little"),
    "/KHL/NH": EXAMPLE_HOST,
    "/KHL/CH": EXAMPLE_HOST + (1767225300).to_bytes(4, "little"),
}
# The paths of the TLS child, each with the claims that cite the revision that
# first lists it and the one that first describes it.
TLS_PATHS = {"/LNI/TLS": ("H1", "H2"), "/PUSH/TLS": ("H3", "H3"), "/QH2/TLS": ("H4", "H5")}
# The examples of the structure of a packet, in order: the text on the page and the tree.
CHILD = {"name": "A", "payload": "01 02"}
STRUCTURE_EXAMPLES = {
    "`/A` with a payload": CHILD,
    "`/X` with the child `/X/A`": {"name": "X", "children": [CHILD], "payload": ""},
    "`/X` with the child `/X/A` and a payload": {"name": "X", "children": [CHILD], "payload": "03 04"},
    "`/A` with no body": {"name": "A", "payload": ""},
    "`/X` with the children `/X/B` and `/X/A`. `/X/B` has the child `/X/B/C` and a payload": {"name": "X", "children": [{"name": "B", "children": [{"name": "C", "payload": "05"}], "payload": "06"}, CHILD], "payload": ""},
}
# The example that shows a header alone: the text on the page, the name and the size of
# the payload.
HEADER_EXAMPLE = ("The header of `/A` with a payload of 300 bytes", "A", 300)
# The examples of data types, in order: the value and the type on the page, and the bytes.
DATA_EXAMPLES = {
    ("1000", "Integer of 32 bits"): (1000).to_bytes(4, "little"),
    ("1000", "Integer of variable length"): (1000).to_bytes(4, "little").rstrip(b"\0"),
    ("2026-01-01 00:00:00 UTC", "Time of 32 bits"): int(datetime(2026, 1, 1, tzinfo=timezone.utc).timestamp()).to_bytes(4, "little"),
    ("192.0.2.1, port 6346", "Node address"): bytes([192, 0, 2, 1]) + (6346).to_bytes(2, "little"),
    ("`example`, with something after it", "String"): b"example\0",
    ("`example`, at the end of a payload", "String"): b"example",
}
# The examples of the header of a UDP datagram, in order: the text on the page, the
# flags, the sequence, the part, the count and the payload.
DATAGRAM_EXAMPLES = {
    "One part, no acknowledgement asked": (0, "00 01", 1, 1, "40 02 41 01 02"),
    "One part, acknowledgement asked": (2, "00 02", 1, 1, "40 02 41 01 02"),
    "The acknowledgement of V2": (0, "00 02", 1, 0, ""),
}
# The packets of a search: the section of the page about each, and the source keys of
# all wiki pages that the page on searching cites.
SEARCH_SECTIONS = {"Q2": "The query: /Q2", "QKR": "The request for a key: /QKR", "QKA": "The answer with a key: /QKA", "QA": "The acknowledgement: /QA"}
SEARCH_KEYS = {*SEARCH_SECTIONS, "DATATYPES", "SEARCH", "SEARCHKEY", "SEARCHDESC", "LANGUAGE"}
# The strings in the table about /QH2/H/URN, each with the sizes of its hashes.
URN_HASHES = {("bitprint", "bp"): [20, 24], ("sha1",): [20], ("tree:tiger/", "ttr"): [24], ("md5",): [16], ("ed2k",): [16]}
WRITERS_HEADER = "| ID | Path | Client | Payload | Source |"
# The bit counts that the vectors of the word hash page use.
WORD_HASH_VECTOR_BITS = {10, 13, 16, 20}
REVISION = r"(\d+) of (\d{4}-\d\d-\d\d)"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def table_paths():
    # Each path in the first column of a table, with the first section that has it. The
    # pages under specifications/ come first.
    found = {}
    for file in [*sorted((BASE / "specifications").glob("*.md")), *sorted((BASE / "identifiers").glob("*.md"))]:
        for part in file.read_text(encoding="utf-8").split("\n## ")[1:]:
            for path in re.findall(r"^\| ((?:/[A-Za-z0-9]{1,8}){2,}) \| ", part, re.M):
                found.setdefault(path, (file, part.splitlines()[0]))
    return found


# The pages with a few short packets: the sections with the names, the wiki sources in the
# order of the claims, and the names that the wiki lists for each packet.
IN_CRAWLED = [f"{node}/{name}" for node in ("SELF", "NH", "NL") for name in ("NA", "HS", "GPS", "NAME")]
OTHER_PACKETS = {
    "hub-advertisement": (["The packet: /HAW"], ["HAW"] * 5, {"HAW": ["NA", "HS", "V"]}),
    "user-profile": (["The exchange"], ["UPROC", "UPROD", "PROFILE"], {"UPROC": [], "UPROD": ["XML"]}),
    "crawler": (["The request: /CRAWLR", "The answer: /CRAWLA"], ["CRAWLR", "CRAWLR", "CRAWLA", "CRAWLA"],
                {"CRAWLR": ["RLEAF", "RNAME", "RGPS", "REXT"], "CRAWLA": ["SELF", "SELF/HUB", "SELF/LEAF", "NH", "NL", *IN_CRAWLED]}),
}


# The pages with packets that the two wiki templates do not list: the sections with the
# names, and the names that the inspected clients write in each packet.
CLIENT_PACKETS = {
    "browse-host": (["Albums and folders", "The picture of the user"],
                    {"VF": ["MD", "VF", "FILES"], "PF": ["DN", "PF", "FILES"], "UPROAVTR": ["NAME", "BODY"], "PCH": []}, ["VF", "PF", "PCH"]),
    "chat": (["The packets"], {"CHATREQ": ["USERGUID"], "CHATANS": ["USERGUID", "ACCEPT", "AWAY", "DENY"], "CMSG": ["ACT", "BODY"]}, ["CHATREQ", "CHATANS", "CMSG"]),
}


# The children in the examples, where a packet does not have all of its names there. The
# outer /VF and /PF hold one packet of the same name, which holds no other such packet.
EXAMPLE_CHILDREN = {"CHATANS": ["USERGUID", "ACCEPT"], "CMSG": ["BODY"]}


def short_examples(name, page, roots):
    # The trees of the fixtures, which give the bytes on the page.
    cases = json.loads((BASE / f"tests/{name}.json").read_text(encoding="utf-8"))
    check([v["tree"]["name"] for v in cases] == roots, f"{name}: packets of the examples")
    rows = [re.fullmatch(r"\| (V\d) \| [^|]+ \| `/(\w+)` \| `([0-9A-F ]+)` \|", row) for row in table_rows(section(page, "Example"), "| ID | Step | Packet | Bytes |", f"{name} example")]
    check(all(rows) and len(rows) == len(cases), f"{name}: example rows")
    for index, (v, row) in enumerate(zip(cases, rows), 1):
        tree = v["tree"]
        check(v == {"id": f"V{index}", "origin": "synthetic", "hex": encode(tree).hex(" ").upper(), "tree": tree}, f"{name}: fixture V{index}")
        check(row.groups() == (v["id"], tree["name"], v["hex"]), f"{name}: example V{index} differs from the page")
    return [v["tree"] for v in cases]


def client_packets():
    trees = {}
    for name, (headings, listed, roots) in CLIENT_PACKETS.items():
        page = (BASE / f"specifications/{name}.md").read_text(encoding="utf-8")
        paths = [path for heading in headings for path in re.findall(r"^\| /([A-Z]+/[A-Z]+) \| ", section(page, heading), re.M)]
        check(paths == [f"{root}/{child}" for root, names in listed.items() for child in names], f"{name}: names in the tables")
        for tree in short_examples(name, page, roots):
            trees[tree["name"]] = tree
            root = tree["name"]
            used = [child["name"] for child in tree.get("children", [])]
            if root in listed[root]:
                check(used == [root], f"{name}: packet inside the example of /{root}")
                inner = [child["name"] for child in tree["children"][0]["children"]]
                check(inner == [child for child in listed[root] if child != root], f"{name}: names in the example of /{root}")
            else:
                check(used == EXAMPLE_CHILDREN.get(root, listed[root]), f"{name}: names in the example of /{root}")
    # The album and the folder of the example hold the same file. The page shows the XML.
    page = (BASE / "specifications/browse-host.md").read_text(encoding="utf-8")
    album, folder = ({child["name"]: child["payload"] for child in trees[root]["children"][0]["children"]} for root in ("VF", "PF"))
    check(album["FILES"] == folder["FILES"] == "01 00 00 00" and "whose `/QH2/H/ID` is 1." in page, "file in the example of an album and a folder")
    check(f"`{bytes.fromhex(folder['DN']).decode()}`" in section(page, "Example"), "name of the folder in the example")
    shown = re.findall(r"```xml\n(.*?)\n```", page, re.S)
    check([text.encode().hex(" ").upper() for text in shown] == [album["MD"]], "album in the example")
    ET.fromstring(shown[0])
    check([claim[1:] for claim in wiki_claims(page)] == [("BROWSE", *source_revisions("BROWSE"))] * 3, "claims about browsing in the wiki")
    rows = table_rows(section(page, "The answer"), "| Packet | What it holds | Claims |", "packets of the answer")
    check([re.match(r"\| `/(\w+)` \| ", row)[1] for row in rows] == ["QH2", "VF", "PF", "UPROD", "UPROAVTR", "PCH"], "packets of the answer to a request to browse")
    # The chat has the GUID of the profile, which is that of the node in the query hit, and
    # the text of the message.
    page = (BASE / "specifications/chat.md").read_text(encoding="utf-8")
    text = section(page, "The GUID of the user")
    profile = ET.fromstring(re.findall(r"```xml\n(.*?)\n```", text, re.S)[0])
    guid = uuid.UUID(profile.find("{*}gnutella").get("guid")).bytes_le.hex(" ").upper()
    check(re.findall(r"```text\n(.*?)\n```", text, re.S) == [guid], "bytes of the GUID in the profile")
    page = section(page, "Example")
    hit = json.loads((BASE / "tests/query-hit.json").read_text(encoding="utf-8"))[0]["tree"]
    node = [child["payload"] for child in hit["children"] if child["name"] == "GU"]
    named = [child["payload"] for root in ("CHATREQ", "CHATANS") for child in trees[root]["children"] if child["name"] == "USERGUID"]
    check(node == [guid] and named == [guid] * 2, "GUID in the example of a chat")
    check(f"`{bytes.fromhex(trees['CMSG']['children'][0]['payload']).decode()}`" in page, "message in the example of a chat")


def compare_browsing(found):
    texts = {(str(number), stamp[:10]): text for stamp, number, text in found["Browse Host"]}
    for revision in source_revisions("BROWSE").items():
        check(set(re.findall(r"\[\[(\w+)\]\]", texts.get(revision, ""))) == {"QH2", "VF", "PF"}, "packets that the wiki page Browse Host names")
    print("Browse Host: the wiki page names /QH2, /VF and /PF")


def other_packets():
    for name, (headings, keys, listed) in OTHER_PACKETS.items():
        page = (BASE / f"specifications/{name}.md").read_text(encoding="utf-8")
        paths = [path for heading in headings for path in re.findall(r"^\| /([A-Z]+/[A-Z/]+) \| ", section(page, heading), re.M)]
        inner = re.findall(r"^\| ([A-Z]+) \| ", section(page, headings[-1]), re.M)
        paths += [f"CRAWLA/{node}/{child}" for node in ("SELF", "NH", "NL") for child in inner]
        check(paths == [f"{root}/{path}" for root, names in listed.items() for path in names], f"{name}: names in the tables")
        for index, tree in enumerate(short_examples(name, page, list(listed)), 1):
            children = tree.get("children", [])
            used = {child["name"] for child in children} | {f"{child['name']}/{below['name']}" for child in children for below in child.get("children", [])}
            check(used <= set(listed[tree["name"]]), f"{name}: names in example V{index}")
        claims = [(f"H{number}", key, *source_revisions(key)) for number, key in enumerate(keys, 1)]
        check(wiki_claims(page) == claims, f"{name}: claims about the wiki")
    # The profile is the one that the page shows.
    page = (BASE / "specifications/user-profile.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/user-profile.json").read_text(encoding="utf-8"))
    shown = re.findall(r"```xml\n(.*?)\n```", page, re.S)
    check([text.encode().hex(" ").upper() for text in shown] == [cases[1]["tree"]["children"][0]["payload"]], "profile in the example")


def compare_other_packets(found):
    # The wiki page lists the names of the tables. CRAWLA writes * for SELF, NH and NL.
    for name, (_, keys, listed) in OTHER_PACKETS.items():
        for key in dict.fromkeys(keys):
            title = {"PROFILE": "User Profile Challenge and Delivery"}.get(key, key)
            texts = {(str(number), stamp[:10]): text for stamp, number, text in found[title]}
            for revision in source_revisions(key).items():
                check(revision in texts, f"{key} source revision not in the export")
                names = re.findall(rf"^\* /{key}/([A-Z*/]+)", texts[revision], re.M)
                names = [path for path in names if "*" not in path] + [path.replace("*", node) for node in ("SELF", "NH", "NL") for path in names if "*" in path]
                check(names == listed.get(key, []), f"names that the wiki page {key} lists")
    print("/HAW, /UPROC, /UPROD, /CRAWLR and /CRAWLA: the wiki pages list the names in the tables")


def name_index(hub_names):
    # The index holds the names in the tables of the pages, and no other.
    found = table_paths()
    answer = (BASE / "specifications/hub-list-request.md", "The answer: /KHLA")
    # The page about /KHLA gives the children of NH and CH once, without their path.
    found.update({f"/KHLA/{name}": answer for name in hub_names})
    # The same holds for the page about /CRAWLA and the children of SELF, NH and NL.
    crawler = (BASE / "specifications/crawler.md", "The answer: /CRAWLA")
    found.update({f"/CRAWLA/{name}": crawler for name in OTHER_PACKETS["crawler"][2]["CRAWLA"]})
    links = {}
    for path, (file, heading) in found.items():
        anchor = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        place = file.name if file.parent.name == "identifiers" else f"../specifications/{file.name}"
        links.setdefault(path.rpartition("/")[2], []).append((path, f"[{path}]({place}#{anchor})"))
    names = sorted(links, key=lambda name: (name.lower(), name))
    expected = [f"| /{name} | {', '.join(link for _, link in sorted(links[name]))} |" for name in names]
    page = (BASE / "identifiers/packets.md").read_text(encoding="utf-8")
    rows = table_rows(section(page, "Names inside the packets"), "| Path ends in | Paths |", "index of names")
    check(rows == expected, "index of names: " + ("\n".join(sorted(set(expected) ^ set(rows))) or "order"))
    return len(found)


def described_roots():
    # Each root packet has a page, as README.md says.
    page = (BASE / "identifiers/packets.md").read_text(encoding="utf-8")
    rows = table_rows(section(page, "Root packets and their pages"), "| Packet | What it is for | Pages |", "root packets")
    found = [(name, tuple(re.findall(r"\]\(([^)#]+)\)", row))) for row in rows for name in re.findall(r"`/(\w+)`", row.split(" | ")[0])]
    named = dict(found)
    check(len(named) == len(found) and set(named) <= ROOTS, "root packets and their pages")
    for name, pages in named.items():
        check(pages, f"no page for /{name}")
        for link in pages:
            described = (BASE / "identifiers" / link).read_text(encoding="utf-8")
            check(re.search(rf"(?<![\w/])/{name}\b", described), f"/{name} is not on the page {link}")
    stated = re.findall(r"describes all (\d+) root packets that the wiki lists", (BASE / "README.md").read_text(encoding="utf-8"))
    check(set(named) == ROOTS and stated == [str(len(ROOTS))], "count of root packets in README.md")
    rows = table_rows(section(page, "Root packets for browsing and chat"), "| Packet | What it is for | Page |", "root packets for browsing and chat")
    found = [(name, *re.findall(r"\]\(\.\./specifications/([a-z-]+)\.md\)", row)) for row in rows for name in re.findall(r"`/(\w+)`", row.split(" | ")[0])]
    check(found == [(root, name) for name, (_, listed, _) in CLIENT_PACKETS.items() for root in listed], "root packets for browsing and chat")


def inventory():
    page = (BASE / "identifiers/packets.md").read_text(encoding="utf-8")
    rows = section(page, "Names that the wiki lists").splitlines()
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


def source_revisions(key):
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    cited = sources.split("## Historical wiki pages")[1].split("\n## ")[0]
    source = re.findall(rf"^\| {key} \| [^|\n]+ \| ([^|\n]+) \|$", cited, re.M)
    check(len(source) == 1, f"{key} source row")
    entries = [re.fullmatch(REVISION, entry) for entry in source[0].split(", ")]
    check(all(entries), f"{key} source revision syntax")
    catalogued = dict(entry.groups() for entry in entries)
    check(len(catalogued) == len(entries), f"duplicate {key} source revision")
    return catalogued


def section(page, heading):
    # The text below a second-level heading, up to the next one.
    found = page.split(f"\n## {heading}\n")
    check(len(found) == 2, f"one section {heading}")
    return found[1].split("\n## ")[0]


def only_tables_in(page, headings, label):
    # A table in another place would pass unread.
    sections = [section(page, heading) for heading in headings]
    check(sum(text.count("|") for text in sections) == page.count("|"), f"table row outside the sections of {label}")
    return sections


def table_rows(text, header, label):
    # The rows of the only table in the text, without its two header lines.
    tables = re.findall(r"(?:^\|.*\n?)+", text, re.M)
    check(len(tables) == 1, f"one {label} table")
    table = tables[0].splitlines()
    check(len(table) == sum("|" in line for line in text.splitlines()), f"table row outside the {label} table")
    check(table[:2] == [header, "|" + "---|" * (header.count("|") - 1)], f"{label} table header")
    check(len(table) > 2, f"{label} table is empty")
    return table[2:]


# The names that the inspected clients add to a /QH2, in the order of the page.
ADDED_TO_HITS = ["/QH2/UNSTA", "/QH2/UP", "/QH2/gtkgV", "/QH2/H/BOGUS", "/QH2/H/COLLECT", "/QH2/H/DN/P"]


def claims_columns():
    pages = set()
    # Each claim that a table names in its column Claims has a row on the same page.
    for file in sorted((BASE / "specifications").glob("*.md")):
        page = file.read_text(encoding="utf-8")
        declared = set(re.findall(r"^\| ([A-Z]\d+) \| ", page, re.M))
        for table in re.findall(r"^\|.*\| Claims \|\n\|[-|]+\|\n((?:\|.*\n)+)", page, re.M):
            pages.add(file.stem)
            for row in table.splitlines():
                cell = row.rstrip("| ").rpartition("| ")[2]
                check(re.fullmatch(r"[A-Z]\d+(?:(?:, | to )[A-Z]\d+)*", cell), f"{file.name}: column Claims: {cell}")
                named = set(re.split(", | to ", cell))
                for letter, first, other, last in re.findall(r"([A-Z])(\d+) to ([A-Z])(\d+)", cell):
                    check(letter == other and int(first) < int(last), f"{file.name}: range in the column Claims: {cell}")
                    named |= {f"{letter}{number}" for number in range(int(first), int(last) + 1)}
                check(named <= declared, f"{file.name}: no row for a claim in the column Claims: {cell}")
        # The table of the ways to send a query has a row of claims in place of a column.
        for row in re.findall(r"^\| Claims \| .*$", page, re.M):
            own = re.sub(r"\[[^\]]*\]\([^)]*\)", "", row)
            check(set(re.findall(r"\b[A-Z]\d+\b", own)) <= declared, f"{file.name}: no row for a claim in the row Claims: {row}")
    check({"query-hit", "push", "neighbour-information"} <= pages, "pages with a column Claims")


def query_hit(names):
    # The page on query hits, beside what single_example() checks: the hashes, the
    # examples of a hash, the names that clients add, and the archive page with the
    # first revisions of each name of the wiki.
    page = (BASE / "specifications/query-hit.md").read_text(encoding="utf-8")
    hashes = []
    for row in table_rows(section(page, "The hashes of a file"), "| String | Hash |", "hash in a hit"):
        match = re.fullmatch(r"\| (`[^`|]+`(?: or `[^`|]+`)*) \| ([^|]+) \|", row)
        check(match, "hash in a hit: row syntax")
        hashes.append((tuple(re.findall(r"`([^`]+)`", match[1])), [int(size) for size in re.findall(r"(\d+) bytes", match[2])]))
    check(hashes == list(URN_HASHES.items()), "hash in a hit: strings or sizes")
    cases = json.loads((BASE / "tests/urn-in-hits.json").read_text(encoding="utf-8"))
    check(len(cases) == 2, "hash in a hit: example count")
    rows = []
    for index, (v, family) in enumerate(zip(cases, (("sha1",), ("bitprint", "bp"))), 2):
        key = f"hash in a hit: example V{index}"
        tree = synthetic_tree(v, index, key)
        start = family[-1].encode("ascii") + b"\0"
        payload = bytes.fromhex(tree["payload"])
        check(set(tree) == {"name", "payload"} and tree["name"] == "URN", f"{key} name")
        check(payload.startswith(start) and len(payload) == len(start) + sum(URN_HASHES[family]), f"{key} payload")
        rows.append(f"| V{index} | `{family[-1]}` | `{v['hex']}` |")
    check(table_rows(section(page, "Examples of a hash"), "| ID | String | Bytes |", "hash in a hit: example") == rows, "hash in a hit: examples differ from the page")
    added = [re.match(r"\| (/QH2(?:/[A-Za-z0-9]{1,8})+) \| ", row) for row in table_rows(section(page, "Names that clients add"), "| Path | What it says | Payload | Claims |", "added names")]
    check(all(added) and [match[1] for match in added] == ADDED_TO_HITS, "names that clients add")
    check(not set(ADDED_TO_HITS) & set(names), "a name that clients add is in a table of the wiki's names")
    claim = re.findall(r"^\| H17 \| The page does not have the names (.+?)\. ", page, re.M)
    check(len(claim) == 1 and re.findall(r"`(\w+)`", claim[0]) == [match[1].rpartition("/")[2] for match in added], "names that clients add: claim H17")
    return names, [match[1] for match in added], hit_revisions(names)


def hit_revisions(names):
    page = (BASE / "archive/names-in-hits.md").read_text(encoding="utf-8")
    text = only_tables_in(page, ["Names"], "names in hits")[0]
    rows = {}
    for row in table_rows(text, "| Path | First listed | First described | Source |", "names in hits"):
        match = re.fullmatch(rf"\| (/QH2(?:/[A-Za-z0-9]{{1,8}})+) \| {REVISION} \| (?:{REVISION}|In the list only) \| QH2 \|", row)
        check(match, "names in hits: row syntax")
        path, listed, listed_on, described, described_on = match.groups()
        check(path not in rows, f"{path} twice on the archive page")
        rows[path] = ((listed, listed_on), (described, described_on) if described else None)
    check(list(rows) == sorted(names), "names in hits: the archive page differs from the tables")
    cited = {revision for pair in rows.values() for revision in pair if revision}
    check(cited == set(source_revisions("QH2").items()), "names in hits: revisions differ from the QH2 source row")
    return rows


def compare_hit_names(ordered, names, added):
    # The tables and the lists of the wiki page hold the same names, and no revision
    # holds a name that the page calls added.
    text = {str(number): text for _, number, text in ordered}["85152"]
    listed, path = set(), None
    for line in re.sub(r"(?s)<!--.*?-->", "", text).splitlines():
        if match := re.match(r"=+ */?(QH2[\w/]*) ", line):
            path = f"/{match[1]}"
        elif match := re.match(r"\* (?:/QH2/[\w/]*/)?([A-Z][A-Z0-9]*) - ", line):
            listed.add(f"{path}/{match[1]}")
    check(listed == set(names), f"names in the tables and in the wiki: {listed ^ set(names)}")
    for name in added:
        word = rf"(?<![a-zA-Z0-9]){name.rpartition('/')[2]}(?![a-zA-Z0-9])"
        check(not any(re.search(word, text) for _, _, text in ordered), f"the name of {name} is in the wiki page QH2")
    print("/QH2: the tables hold every name that the wiki page lists, and the added names are in no revision")


def software():
    # The names in the table of the wiki page SOFTWARE, with the revision that
    # first lists each and the one from which it is not listed, if any.
    page = (BASE / "archive/wiki-software.md").read_text(encoding="utf-8")
    table = [line for line in page.splitlines() if "|" in line]
    check("\n".join(table) in page, "one wiki-software table")
    check(page.count("(source SOFTWARE)") == 1, "wiki-software source")
    check(table[:2] == ["| Name | First listed | Not listed from |", "|---|---|---|"], "wiki-software table header")
    names = {}
    for index, row in enumerate(table[2:], 1):
        match = re.fullmatch(rf"\| ([A-Za-z0-9]+(?: [A-Za-z0-9]+)*) \| {REVISION} \|(?: {REVISION})? \|", row)
        check(match, f"wiki-software row {index} syntax")
        name, first, first_on, last, last_on = match.groups()
        check(name not in names, f"wiki-software row {name} repeated")
        check(last is None or first_on <= last_on and first != last, f"wiki-software row {name} revisions")
        names[name] = [(first, first_on), (last, last_on) if last else None]
    check(names and list(names) == sorted(names, key=str.lower), "wiki-software rows out of order")
    cited = {entry for pair in names.values() for entry in pair if entry}
    check(cited == set(source_revisions("SOFTWARE").items()), "wiki-software revisions differ from the SOFTWARE source row")
    return names


def table_names(text):
    # The first cell of each table row: up to a line break, and the text of a link.
    cells = re.findall(r"(?s)<tr[^>]*>\s*<td[^>]*>(.*?)</td>", text)
    return {re.sub(r"^\[\S+ (.+)\]$", r"\1", cell.split("<br>")[0].strip()) for cell in cells}


def compare_software(ordered, names):
    revisions = [((str(number), stamp[:10]), table_names(text)) for stamp, number, text in ordered]
    check(set().union(*(listed for _, listed in revisions)) == set(names), "wiki-software names differ from the export")
    for name, expected in names.items():
        present = [name in listed for _, listed in revisions]
        first = present.index(True)
        end = present.index(False, first) if False in present[first:] else None
        check(True not in present[end:] if end else True, f"wiki-software row {name} listed again")
        check([revisions[first][0], revisions[end][0] if end else None] == expected, f"wiki-software row {name}")


def is_heading_of(title, path):
    return bool(re.match(rf"/?{re.escape(path[1:])}(?![\w/])", title))


def find_name(text, path):
    # Whether a revision of a wiki page lists a path, and describes it. This
    # knows the forms that the pages use: a "Children" list with the name or the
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
            listed |= bool(re.search(rf"^\* *(?:{path}|{name})(?: - |[ \t]*$)", body, re.M))
            described |= bool(re.search(rf"^The ''{name}'' child \w", body, re.M))
    return listed, described


def frame_size(raw):
    # The size of the first frame in the bytes, for the short frames of the fixtures.
    check(raw and raw[0] >> 6 <= 1, "outside fixture flags")
    width = raw[0] >> 6
    return 2 + width + (raw[0] >> 3 & 7) + int.from_bytes(raw[1:1 + width], "little")


def encode(tree):
    # The shortest frame of a tree: a packet without a body has no length field.
    children = b"".join(encode(child) for child in tree.get("children", []))
    payload = bytes.fromhex(tree["payload"])
    body = children + (b"\0" if children and payload else b"") + payload
    return header(tree["name"], len(body), "children" in tree) + body


def header(name, size, compound=False):
    # The control byte, the shortest length field and the name.
    width = (size.bit_length() + 7) // 8
    check(width <= 3, "size of a body")
    return bytes([(width << 6 | len(name) - 1 << 3 | 4 * compound) or 4]) + size.to_bytes(width, "little") + name.encode("ascii")


def decode(raw, level=0):
    # The fixtures decoded here contain one level of children and no parent payload.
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
    # The compound flag of a packet with no body is ignored.
    if ctrl & 4 and body:
        children = []
        while body:
            end = frame_size(body)
            children.append(decode(body[:end], level + 1))
            body = body[end:]
        return {"name": name, "children": children, "payload": ""}
    return {"name": name, "payload": body.hex(" ").upper()}


def examples():
    docs = (BASE / "specifications/framing.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/framing.json").read_text(encoding="utf-8"))
    expected = {f"{kind}-{name}" for name in ("PI", "PO") for kind in ("F2", "F3")} | {"F5-PI", "F4-X-A"}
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
            check((raw[0] >> 6, raw[0] & 4) == {"F2": (0, 0), "F3": (1, 0), "F5": (1, 4)}[kind], "length width or compound flag")
            cells = {"F2": "Omitted | Clear", "F3": "One zero byte | Clear", "F5": "One zero byte | Set"}[kind]
            check(f"| {kind} | {cells} | /{name} | `{v['hex']}` |" in docs.splitlines(), "document row")
        trees[key] = tree
    for name in ("PI", "PO"):
        check(trees["F2-" + name] == trees["F3-" + name], "equivalence")
    check(trees["F5-PI"] == trees["F3-PI"], "equivalence")


def synthetic_tree(v, index, key):
    # The tree of a synthetic example, whose bytes are the shortest frame of it.
    check(set(v) == {"id", "origin", "hex", "tree"} and v["id"] == f"V{index}" and v["origin"] == "synthetic", key)
    raw = bytes.fromhex(v["hex"])
    check(raw.hex(" ").upper() == v["hex"] and decode(raw) == v["tree"], f"{key} tree")
    check(encode(v["tree"]) == raw, f"{key} length fields")
    return v["tree"]


def packet_structure():
    page = (BASE / "specifications/packet-structure.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/packet-structure.json").read_text(encoding="utf-8"))
    built = {text: encode(tree).hex(" ").upper() for text, tree in STRUCTURE_EXAMPLES.items()}
    expected = [{"id": f"V{index}", "origin": "synthetic", "hex": built[text], "tree": tree}
                for index, (text, tree) in enumerate(STRUCTURE_EXAMPLES.items(), 1)]
    text, name, size = HEADER_EXAMPLE
    built[text] = header(name, size).hex(" ").upper()
    expected.append({"id": f"V{len(built)}", "origin": "synthetic", "hex": built[text], "name": name, "payload_size": size})
    check(cases == expected, "packet structure fixtures")
    examples, parts = section(page, "Examples").split("\nThese are the parts of V3:\n")
    rows = [f"| {v['id']} | {text} | `{v['hex']}` |" for v, text in zip(cases, built)]
    check(table_rows(examples, "| ID | Packet | Bytes |", "packet structure example") == rows, "packet structure examples differ from the page")
    # One byte each for the control byte, the length and the name, then the child with the
    # bytes of V1, the zero byte and the payload.
    pieces = [*cases[2]["hex"].split()[:3], cases[0]["hex"], "00", cases[2]["tree"]["payload"]]
    check([row.split(" | ")[0] for row in table_rows(parts, "| Bytes | Part |", "packet structure part")] == [f"| `{piece}`" for piece in pieces], "parts of V3 differ from its bytes")
    check(not {tree["name"] for tree in STRUCTURE_EXAMPLES.values()} & ROOTS, "illustrative name in historical inventory")
    check({claim[1:] for claim in wiki_claims(page)} == {("FRAME", "1636"), ("DATATYPES", "85128")}, "revisions of the claims about the structure of a packet")


def wiki_claims(page):
    # The claims about the wiki: the identifier, the source key and the revision of each
    # row. The revision is in the catalogue. The identifiers of a page can have gaps.
    claims = []
    for row in table_rows(section(page, "What the wiki says"), "| ID | Claim | Kind and evidence |", "claims about the wiki"):
        match = re.fullmatch(r"\| (H\d+) \| .* \| History\. ([A-Z0-9]+), revision (\d+), sections? .*\. \|", row)
        check(match, "syntax of a claim about the wiki")
        claims.append(match.groups())
    check(all(number in source_revisions(key) for _, key, number in claims), "revision of a claim about the wiki")
    return claims


def connections():
    # The example of /CLOSE, whose reason the page gives as text.
    page = section((BASE / "specifications/connections.md").read_text(encoding="utf-8"), "Saying why a connection closes")
    cases = json.loads((BASE / "tests/connections.json").read_text(encoding="utf-8"))
    check(len(cases) == 1, "example of /CLOSE")
    tree = synthetic_tree(cases[0], 1, "example of /CLOSE")
    reason = re.findall(r"The reason is `([ -~]+)`", page)
    check(tree["name"] == "CLOSE" and "children" not in tree and reason == [bytes.fromhex(tree["payload"]).decode("ascii")], "reason in the example of /CLOSE")
    rows = table_rows(page, "| ID | Packet | Bytes |", "example of /CLOSE")
    check(rows == [f"| V1 | `/CLOSE` with a reason and no children | `{cases[0]['hex']}` |"], "example of /CLOSE differs from the page")


def gwebcache():
    # The answer in the example has the layouts of the page, its candidates are addresses for
    # documentation, and the first one is the hub of the page on the TCP connection.
    page = (BASE / "specifications/gwebcache.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)```", section(page, "Example"), re.S)
    check(len(blocks) == 2 and re.match(r"GET /gwc\.php\?client=[A-Z]{4}[0-9.]{1,16}&net=gnutella2&get=1&ping=1 HTTP/1\.1\n", blocks[0]), "request of the GWebCache example")
    layouts = {"I": r"I\|pong\|[^|]+\|gnutella2", "H": r"H\|((?:192\.0\.2|198\.51\.100|203\.0\.113)\.\d+:\d+)\|(\d+)", "U": r"U\|http://[^|]+\|\d+"}
    matches = [re.fullmatch(layouts.get(line[0], "$^"), line) for line in blocks[1].splitlines()]
    check(all(matches) and [match[0][0] for match in matches] == list("IHHU"), "answer of the GWebCache example")
    hosts = [match.groups() for match in matches[1:3]]
    tcp = (BASE / "specifications/tcp-connection.md").read_text(encoding="utf-8")
    check(f"Listen-IP: {hosts[0][0]}\n" in section(tcp, "The three blocks").split("The hub answers:")[1], "first candidate of the GWebCache example")
    ages = " and ".join(str(int(age) // 60) for _, age in hosts)
    check(all(int(age) % 60 == 0 for _, age in hosts) and f"Their ages, {ages} minutes," in page, "ages of the GWebCache example")


def compression():
    # The three parts are one zlib stream. One decompressor gives a whole packet for each.
    page = (BASE / "specifications/compression.md").read_text(encoding="utf-8")
    cases, first = (json.loads((BASE / f"tests/{name}.json").read_text(encoding="utf-8")) for name in ("compression", "first-search"))
    check([(v["packet"], v["hex"]) for v in cases] == [("/PI", "08 50 49"), ("/QA", first[1]["hex"]), ("/QH2", first[4]["hex"])], "packets of the compressed connection")
    stream = zlib.decompressobj()
    rows = []
    for index, v in enumerate(cases, 1):
        packet, sent = bytes.fromhex(v["hex"]), bytes.fromhex(v["compressed"])
        check(v == {"id": f"V{index}", "origin": "synthetic", "packet": v["packet"], "hex": packet.hex(" ").upper(), "compressed": sent.hex(" ").upper()}, f"compression fixture V{index}")
        check(sent.startswith(b"\x78\x9c") == (index == 1) and sent.endswith(b"\x00\x00\xff\xff"), f"header or flush of compression example V{index}")
        check(stream.decompress(sent) == packet, f"compression example V{index} gives another packet")
        rows.append(f"| V{index} | `{v['packet']}` | {len(packet)} | {len(sent)} | `{v['compressed']}` |")
    check(table_rows(section(page, "Example"), "| ID | Packet | Bytes of the packet | Bytes sent | What is sent |", "compressed connection") == rows, "compression example differs from the page")
    check([len(v["compressed"]) > len(v["hex"]) for v in cases] == [True, True, False], "sizes in the compression example")


ADDRESS = r"(?:192\.0\.2|198\.51\.100)\.\d{1,3}"
ADDRESS_PORT = ADDRESS + r":\d{1,5}"


# Tiger, for the page on tree hashes. Python has no Tiger of its own. The generator of the
# designers fills the four tables, so the script holds no table.
TIGER_START = (0x0123456789ABCDEF, 0xFEDCBA9876543210, 0xF096A5B4C3B2E187)
TIGER_MASK = (1 << 64) - 1


def tiger_compress(t, block, state):
    a, b, c = state
    x = list(struct.unpack("<8Q", block))
    for turn, factor in enumerate((5, 7, 9)):
        if turn:
            x[0] = x[0] - (x[7] ^ 0xA5A5A5A5A5A5A5A5) & TIGER_MASK
            x[1] ^= x[0]
            x[2] = x[2] + x[1] & TIGER_MASK
            x[3] = x[3] - (x[2] ^ (~x[1] & TIGER_MASK) << 19 & TIGER_MASK) & TIGER_MASK
            x[4] ^= x[3]
            x[5] = x[5] + x[4] & TIGER_MASK
            x[6] = x[6] - (x[5] ^ (~x[4] & TIGER_MASK) >> 23) & TIGER_MASK
            x[7] ^= x[6]
            x[0] = x[0] + x[7] & TIGER_MASK
            x[1] = x[1] - (x[0] ^ (~x[7] & TIGER_MASK) << 19 & TIGER_MASK) & TIGER_MASK
            x[2] ^= x[1]
            x[3] = x[3] + x[2] & TIGER_MASK
            x[4] = x[4] - (x[3] ^ (~x[2] & TIGER_MASK) >> 23) & TIGER_MASK
            x[5] ^= x[4]
            x[6] = x[6] + x[5] & TIGER_MASK
            x[7] = x[7] - (x[6] ^ 0x0123456789ABCDEF) & TIGER_MASK
        for word in x:
            c ^= word
            o = c.to_bytes(8, "little")
            a = a - (t[0][o[0]] ^ t[1][o[2]] ^ t[2][o[4]] ^ t[3][o[6]]) & TIGER_MASK
            b = (b + (t[3][o[1]] ^ t[2][o[3]] ^ t[1][o[5]] ^ t[0][o[7]])) * factor & TIGER_MASK
            a, b, c = b, c, a
    return a ^ state[0], b - state[1] & TIGER_MASK, c + state[2] & TIGER_MASK


def tiger_tables():
    text = b"Tiger - A Fast New Hash Function, by Ross Anderson and Eli Biham"
    t = [[i * 0x0101010101010101 for i in range(256)] for _ in range(4)]
    state, turn = TIGER_START, 2
    for _ in range(5):
        for i in range(256):
            for box in t:
                turn += 1
                if turn == 3:
                    turn, state = 0, tiger_compress(t, text, state)
                for col, other in enumerate(state[turn].to_bytes(8, "little")):
                    mask = 255 << 8 * col
                    one, two = box[i], box[other]
                    box[i] = one & ~mask | two & mask
                    box[other] = box[other] & ~mask | one & mask
    return t


TIGER_TABLES = tiger_tables()


def tiger(data):
    state = TIGER_START
    full = data + b"\x01"
    full += bytes(-(len(full) + 8) % 64) + struct.pack("<Q", 8 * len(data))
    for i in range(0, len(full), 64):
        state = tiger_compress(TIGER_TABLES, full[i:i + 64], state)
    return struct.pack("<3Q", *state)


def tree_levels(data):
    row = [tiger(b"\x00" + data[i:i + 1024]) for i in range(0, len(data) or 1, 1024)]
    out = [row]
    while len(row) > 1:
        row = [tiger(b"\x01" + row[i] + row[i + 1]) if i + 1 < len(row) else row[i] for i in range(0, len(row), 2)]
        out.insert(0, row)
    return out


def dime_records(message):
    # Each record: the first byte without the version, the kind of the type, the identifier, the type, the data.
    records, at = [], 0
    while at < len(message):
        head = message[at:at + 12]
        check(len(head) == 12 and head[0] >> 3 == 1 and not head[1] & 15, "header of a DIME record")
        at += 12
        fields = []
        for size in (int.from_bytes(head[i:j], "big") for i, j in ((2, 4), (4, 6), (6, 8), (8, 12))):
            end = at + size + -size % 4
            check(end <= len(message) and not any(message[at + size:end]), "padding of a DIME record")
            fields.append(message[at:at + size])
            at = end
        check(not fields[0], "options of a DIME record")
        records.append((head[0] & 7, head[1] >> 4, *fields[1:]))
    return records


def tree_hash():
    # The script computes the test values and the tree of the example, and reads the records of
    # the fixture. The page has the same hashes, headers, document, sizes and root.
    page = (BASE / "specifications/tree-hash.md").read_text(encoding="utf-8")
    base32 = lambda digest: base64.b32encode(digest).decode().rstrip("=")
    files = {"Empty": b"", "One byte `00`": b"\0", "1024 times the letter `A`": b"A" * 1024, "1025 times the letter `A`": b"A" * 1025}
    check(table_rows(section(page, "Test values"), "| File | Root |", "test values") == [f"| {name} | `{base32(tree_levels(data)[0][0])}` |" for name, data in files.items()], "test values of the tree hash")
    fixture, = json.loads((BASE / "tests/tree-hash.json").read_text(encoding="utf-8"))
    data = b"".join(letter.encode() * times for letter, times in fixture["file"])
    levels = tree_levels(data)
    hashes = [digest for level in levels for digest in level]
    root = base32(hashes[0])
    check({key: fixture[key] for key in ("id", "origin", "root", "hashes")} == {"id": "V1", "origin": "synthetic", "root": root, "hashes": [digest.hex(" ").upper() for digest in hashes]}, "hashes of the tree fixture")
    example = section(page, "Example")
    rows, number = [], 0
    for depth, level in enumerate(levels, 1):
        step = 1024 << len(levels) - depth
        for index, digest in enumerate(level):
            number += 1
            covers = "The whole file" if depth == 1 else f"Bytes {index * step} to {min(len(data), (index + 1) * step) - 1}"
            rows.append(f"| {depth} | {number} | {covers} | `{digest.hex(' ').upper()}` |")
    check(table_rows(example, "| Level | Hash | Covers | Bytes |", "tree") == rows, "table of the tree")
    message = bytes.fromhex(fixture["hex"])
    description, serialized = dime_records(message)
    breadth = b"http://open-content.net/spec/thex/breadthfirst"
    check(description[:4] == (4, 1, b"", b"text/xml") and serialized[:2] == (2, 2) and serialized[3] == breadth, "records of the tree")
    check(serialized[4] == b"".join(hashes), "hashes in the second record")
    document = ET.fromstring(description[4])
    values = {(element.tag, name): value for element in document for name, value in element.attrib.items()}
    check(values == {("file", "size"): str(len(data)), ("file", "segmentsize"): "1024", ("digest", "algorithm"): "http://open-content.net/spec/digest/tiger", ("digest", "outputsize"): "24", ("serializedtree", "depth"): str(len(levels)), ("serializedtree", "type"): breadth.decode(), ("serializedtree", "uri"): serialized[2].decode()}, "description of the tree")
    records = section(page, "The two records")
    listed = re.findall(r"^\| `(\w+)` \| `(\w+)` \| (.*) \|$", records, re.M)
    check([row[:2] for row in listed] == list(values), "attributes of the description on the page")
    fixed = {("file", "segmentsize"), ("digest", "algorithm"), ("digest", "outputsize"), ("serializedtree", "type")}
    check(all((text.strip("`") == values[element, name]) == ((element, name) in fixed) for element, name, text in listed), "values of the description on the page")
    xml = re.findall(r"```xml\n(.*?)```", example, re.S)
    check([block.replace("\n", "\r\n").encode() for block in xml] == [description[4]], "document on the page")
    blocks = re.findall(r"```text\n(.*?)```", page, re.S)
    first = 12 + len(b"text/xml") + len(description[4]) + -len(description[4]) % 4
    check(len(blocks) == 5 and [block.strip() for block in blocks[3:]] == [message[at:at + 12].hex(" ").upper() for at in (0, first)], "headers of the records on the page")
    sizes = f"takes {first} bytes: a header, the type and {len(description[4])} bytes of XML", f"takes {len(message) - first} bytes: a header, the identifier of {len(serialized[2])} bytes, the type of {len(breadth)} bytes, and the six hashes in the order of the table, {len(serialized[4])} bytes"
    check(all(size in example for size in sizes) and f"The file has {len(data)} bytes" in example and len(hashes) == 6, "sizes in the example of the tree")
    path = "/uri-res/N2X?urn:sha1:" + base64.b32encode(hashlib.sha1(data).digest()).decode()
    check(blocks[0] == f"X-Thex-URI: {path};{root}\n" and blocks[1].startswith(f"GET {path} HTTP/1.1\n"), "path of the tree")
    recipe = f"{fixture['file'][0][1]} times the letter `{fixture['file'][0][0]}`, " + " and ".join(f"{times} times `{letter}`" for letter, times in fixture["file"][1:])
    check(recipe in example, "content of the file in the example of the tree")
    host = blocks[1].splitlines()[1]
    check(f"uploader at {host.removeprefix('Host: ').split(':')[0]} for it" in example, "host in the request for the tree")
    check("\nAccept: application/dime\n" in blocks[1] and "\nContent-Type: application/dime\n" in blocks[2] and blocks[2].startswith("HTTP/1.1 200 "), "format of the tree in the request and in the answer")
    check(f"\nContent-Length: {len(message)}\n" in blocks[2] and all(block.endswith("\n\n") for block in blocks[1:3]), "answer with the tree")
    check(wiki_claims(page) == [("H1", "TIGERTREE", "2862"), *((f"H{number}", "PARTIALFILE", "2868") for number in (2, 3, 4))], "claims about the wiki on the page about tree hashes")


def other_sources(page):
    # Each example in the table of headers has the form that its row states.
    forms = {"X-Alt": ADDRESS_PORT, "Alt-Location": rf"http://{ADDRESS_PORT}/uri-res/N2R\?urn:sha1:[A-Z2-7]{{32}} \d{{4}}-\d\d-\d\dT\d\d:\d\dZ", "X-NAlt": ADDRESS_PORT, "X-Falt": rf"[0-9a-f]{{32}};\d+:{ADDRESS};{ADDRESS_PORT}"}
    rows = table_rows(section(page, "Other nodes with the same file"), "| Header | What an entry holds | Example of an entry |", "headers for other sources")
    found = [re.fullmatch(r"\| `([\w-]+)` \| .* \| `([^`]+)` \|", row) for row in rows]
    check(all(found) and [row[1] for row in found] == list(forms) and all(re.fullmatch(forms[row[1]], row[2]) for row in found), "example of a header for other sources")
    return dict(row.groups() for row in found)


def several_sources(page):
    # The requests of the example: the three sources are those of the text, no request overlaps bytes that
    # have arrived or that another of the first three requests names, the node with a part of the file is
    # asked only for what it has, and the bytes that arrive are the whole file, each of them once.
    text = section(page, "Downloading from several nodes at once")
    rows = table_rows(text, "| Step | Source | `Range` of the request | Answer | Bytes that arrive |", "example with three sources")
    size, part = map(int, re.search(r"The file has (\d+) bytes, and the downloader asks for parts of (\d+) bytes", text).groups())
    partial, first, last = re.search(r"The node at ([\d.]+) is still downloading the file, and its answers have `X-Available-Ranges: bytes (\d+)-(\d+)`", text).groups()
    whole, busy = re.search(r"The node at ([\d.]+) has the whole file, and so has the one at ([\d.]+), which is busy", text).groups()
    asked, have = [], []
    for number, row in enumerate(rows, 1):
        step, source, start, end, status, bytes_ = re.fullmatch(r"\| (\d+) \| ([\d.]+) \| `bytes=(\d+)-(\d+)` \| (\d+).*? \| (.*) \|", row).groups()
        start, end = int(start), int(end)
        check(int(step) == number and start <= end < size and end - start < part, "range in the example with three sources")
        check(source != partial or int(first) <= start and end <= int(last), "range of the node with a part in the example with three sources")
        asked.append((source, start, end))
        check(all(end < a or b < start for a, b in have + [other[1:] for other in asked[:-1] if number <= 3]), "bytes asked for twice in the example with three sources")
        if status == "206":
            a, b = map(int, re.fullmatch(r"(\d+) to (\d+)(?:, then the connection closes)?", bytes_).groups())
            check(a == start and a <= b <= end and bytes_.endswith("closes") == (b < end), "bytes that arrive in the example with three sources")
            have.append((a, b))
        else:
            check(status == "503" and source == busy and bytes_ == "None", "busy answer in the example with three sources")
    check({source for source, _, _ in asked} == {whole, partial, busy} == {source for source, _, _ in asked[:3]}, "sources in the example with three sources")
    have.sort()
    check(have[0][0] == 0 and have[-1][1] == size - 1 and all(b + 1 == a for (_, b), (a, _) in zip(have, have[1:])), "whole file in the example with three sources")


def download():
    # The requests and answers of the example fit together: the hash and the size are those of the
    # query hit, the range is the one requested, and the time of the wait is that of the header.
    page = (BASE / "specifications/download.md").read_text(encoding="utf-8")
    example = section(page, "Example")
    blocks = re.findall(r"```text\n(.*?)```", example, re.S)
    check(len(blocks) == 3 and all(block.endswith("\n\n") for block in blocks), "blocks of the download example")
    lines = [block.splitlines() for block in blocks]
    asked, busy, given = [dict(line.split(": ", 1) for line in block[1:-1]) for block in lines]
    hit = json.loads((BASE / "tests/query-hit.json").read_text(encoding="utf-8"))[0]["tree"]["children"]
    result = {child["name"]: bytes.fromhex(child["payload"]) for child in next(child for child in hit if child["name"] == "H")["children"]}
    address = bytes.fromhex(next(child["payload"] for child in hit if child["name"] == "NA"))
    path = "/uri-res/N2R?urn:sha1:" + base64.b32encode(result["URN"][5:]).decode()
    check(lines[0][0] == f"GET {path} HTTP/1.1" and f"\n{path}\n" in section(page, "The request"), "path of the download example")
    check(other_sources(page)["Alt-Location"].split()[0].endswith(path), "hash in the example of Alt-Location")
    several_sources(page)
    check(asked["Host"] == ".".join(map(str, address[:4])) + f":{int.from_bytes(address[4:], 'little')}", "host of the download example")
    size = int.from_bytes(result["DN"][:4], "little")
    first, last = map(int, re.fullmatch(r"bytes=(\d+)-(\d+)", asked["Range"]).groups())
    check(given["Content-Range"] == f"bytes {first}-{last}/{size}" and int(given["Content-Length"]) == last - first + 1, "range of the download example")
    check(f"`bytes={last + 1}-{size - 1}`" in example and f"SHA-1 of the {size} bytes" in example, "second part of the download example")
    check([block[0].split()[1] for block in lines[1:]] == ["503", "206"] and busy["Content-Length"] == "0", "status lines of the download example")
    queue = dict(key.split("=") for key in busy["X-Queue"].split(","))
    check(list(queue) == re.findall(r"^\| `(\w+)` \|", section(page, "Waiting in a queue"), re.M), "keys of X-Queue in the download example")
    check(f"After {queue['pollMin']} seconds, and before {queue['pollMax']} have passed" in example, "wait of the download example")
    check((queue["pollMin"], queue["pollMax"]) == ("60", "120") and "With `pollMin=60` and `pollMax=120`, Shareaza sends it after 112 seconds" in section(page, "Waiting in a queue"), "time of Shareaza's next request in a queue")
    cited = {"DOWNLOAD": "1662", "PARTIALFILE": "2868", "URN": "2864", "XQUEUE": "1666", "TIGERTREE": "2862", "SOURCEEXCHANGE": "1678"}
    keys = "DOWNLOAD DOWNLOAD PARTIALFILE URN DOWNLOAD DOWNLOAD DOWNLOAD XQUEUE XQUEUE PARTIALFILE PARTIALFILE TIGERTREE PARTIALFILE SOURCEEXCHANGE PARTIALFILE".split()
    check(wiki_claims(page) == [(f"H{number}", key, cited[key]) for number, key in enumerate(keys, 1)], "claims about the wiki on the page about a download")


def seeks(text, value):
    # The query language, as far as the examples of metadata use it: words and excluded words.
    words = re.findall(r"[a-z0-9]+", value.lower())
    return all((term.lstrip("-") in words) != term.startswith("-") for term in text.lower().split())


def in_range(text, value):
    first, dash, last = text.partition("-")
    if not dash:
        return float(value) == float(text)
    return (not first or float(first) <= float(value)) and (not last or float(value) <= float(last))


def metadata():
    page = (BASE / "specifications/metadata.md").read_text(encoding="utf-8")
    schemas = {}
    for row in table_rows(section(page, "Common schemas"), "| Kind of file | Root | Entry | Address of the schema | Some members with text | Members with a number |", "schemas"):
        match = re.fullmatch(r"\| [^|]+ \| `(\w+)` \| `(\w+)` \| `(http://www\.(?:limewire|shareaza)\.com/schemas/\w+\.xsd)` \| ([^|]+) \| ([^|]*)\|", row)
        check(match and match[1] == match[2] + "s" and match[3] not in schemas, "row of the table of schemas")
        schemas[match[3]] = (match[1], match[2], *(set(re.findall(r"`(\w+)`", match[column])) for column in (4, 5)))
    location = "{http://www.w3.org/2001/XMLSchema-instance}noNamespaceSchemaLocation"

    def entry(document):
        # The schema and the only entry of a document with a root.
        root = ET.fromstring(document)
        check(set(root.attrib) == {location} and len(root) == 1, "root of a metadata document")
        plural, singular, *members = schemas[root.attrib[location]]
        check((root.tag, root[0].tag) == (plural, singular) and set(root[0].attrib) <= set.union(*members), "names in a metadata document")
        return root[0]

    def matches(criteria, file):
        numbers = next(schema[3] for schema in schemas.values() if schema[1] == file.tag)
        return criteria.tag == file.tag and all(name in file.attrib and (in_range if name in numbers else seeks)(text, file.attrib[name]) for name, text in criteria.attrib.items())

    cases = json.loads((BASE / "tests/metadata.json").read_text(encoding="utf-8"))
    query, hit = trees = [v["tree"] for v in cases[:2]]
    for index, (v, tree) in enumerate(zip(cases, trees), 1):
        check(v == {"id": f"V{index}", "origin": "synthetic", "hex": encode(tree).hex(" ").upper(), "tree": tree}, f"metadata example V{index}")
    result = next(child for child in hit["children"] if child["name"] == "H")["children"]
    texts = [bytes.fromhex(next(child["payload"] for child in children if child["name"] == "MD")).decode() for children in (query["children"], result)]
    example = section(page, "Example")
    rows = [f"| V{index} | `/{tree['name']}` | {len(encode(tree))} | `{text}` |" for index, (tree, text) in enumerate(zip(trees, texts), 1)]
    check(table_rows(example.partition("In V2,")[0], "| ID | Packet | Bytes in the packet | Text in `MD` |", "metadata packets") == rows, "metadata packets differ from the page")
    check(hit["payload"] == "00 " + query["payload"], "GUID of the metadata example")
    sought, file = map(entry, texts)
    check(matches(sought, file), "the result matches the query of the metadata example")
    shown = re.findall(r"```xml\n(.*?)```", section(page, "The document"), re.S)
    check(len(shown) == 1 and entry(shown[0]).attrib == file.attrib, "the first document on the page about metadata")
    name = bytes.fromhex(next(child["payload"] for child in result if child["name"] == "DN"))
    check(f"the name `{name[4:].decode()}`" in example and f"The file has {int.from_bytes(name[:4], 'little')} bytes." in example, "name or size in the metadata example")
    rows = table_rows(example.partition("the table of schemas")[2], "| ID | Criteria | Match | Why |", "criteria")
    check(len(rows) == len(cases) - 2, "number of criteria")
    for index, (v, row) in enumerate(zip(cases[2:], rows), 3):
        criteria = ET.fromstring(v["criteria"])
        check(v == {"id": f"V{index}", "origin": "synthetic", "criteria": v["criteria"], "match": matches(criteria, file)}, f"criteria V{index}")
        check(any(criteria.tag == schema[1] and set(criteria.attrib) <= schema[2] | schema[3] for schema in schemas.values()), f"names in the criteria V{index}")
        check(row.startswith(f"| V{index} | `{v['criteria']}` | {'Yes' if v['match'] else 'No'} | "), f"criteria V{index} differ from the page")
    check(wiki_claims(page) == [("H1", "Q2", "85149"), ("H2", "QH2", "85152"), ("H3", "QH2", "85152"), *((f"H{number}", "LANGUAGE", "1660") for number in (4, 5, 6))], "claims about the wiki on the page about metadata")


def routing():
    page = (BASE / "specifications/routing.md").read_text(encoding="utf-8")
    check(wiki_claims(page) == [*((f"H{number}", "ROUTE", "1645") for number in range(1, 5)), ("H5", "NODES", "1633")], "sources of the claims about routes")
    # The example uses the GUIDs of the first search and of the push.
    query, hit = (json.loads((BASE / "tests/first-search.json").read_text(encoding="utf-8"))[index]["tree"] for index in (0, 3))
    push = json.loads((BASE / "tests/push.json").read_text(encoding="utf-8"))[0]["tree"]
    node = next(child["payload"] for child in hit["children"] if child["name"] == "GU")
    check(push["children"][0] == {"name": "TO", "payload": node}, "the push of the example goes to another node")
    rows = table_rows(section(page, "Example"), "| GUID | It names | The entry leads to | The hub knows it from |", "routes of the example")
    expected = []
    for guid, *cells in ((query["payload"], "The search", "The connection to the searcher", "The query, [first-search#V1](first-search.md#the-packets)"),
                         (node, "The answering node", "The connection to the answering node", "Its `/LNI`, [neighbour-information#V1](neighbour-information.md#examples)")):
        first, last = (int(byte, 16) for byte in (guid[:2], guid[-2:]))
        check(bytes.fromhex(guid) == bytes(range(first, last + 1)) and last - first == 15, "a GUID of the example is a range of 16 bytes")
        expected.append(f"| `{first:02X}` to `{last:02X}` | " + " | ".join(cells) + " |")
    check(rows == expected, "routes of the example")
    rows = table_rows(section(page, "Forwarding an addressed packet"), "| The packet came | The node can forward it |", "limits on forwarding")
    check(rows == ["| From a leaf over TCP | Anywhere |", "| From a hub | To a leaf only |", "| Over UDP | Not over UDP |"], "limits on forwarding")


def hub_or_leaf():
    page = (BASE / "specifications/hub-or-leaf.md").read_text(encoding="utf-8")
    check(wiki_claims(page) == [(f"H{number}", "NODES", "1633") for number in range(1, 8)], "sources of the claims about roles")


def data_types():
    page = (BASE / "specifications/data-types.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/data-types.json").read_text(encoding="utf-8"))
    built = [(f"V{index}", value, kind, raw.hex(" ").upper()) for index, ((value, kind), raw) in enumerate(DATA_EXAMPLES.items(), 1)]
    check(cases == [{"id": key, "origin": "synthetic", "value": value.replace("`", ""), "type": kind, "hex": raw} for key, value, kind, raw in built], "data type fixtures")
    rows = [f"| {key} | {value} | {kind} | `{raw}` |" for key, value, kind, raw in built]
    check(table_rows(section(page, "Examples"), "| ID | Value | Type | Bytes |", "data type example") == rows, "data type examples differ from the page")
    check({claim[1:] for claim in wiki_claims(page)} == {("DATATYPES", "85128")}, "revisions of the claims about data types")


def udp_header():
    page = (BASE / "specifications/udp-header.md").read_text(encoding="utf-8")
    cases = json.loads((BASE / "tests/udp-header.json").read_text(encoding="utf-8"))
    expected = []
    for index, (flags, sequence, part, count, payload) in enumerate(DATAGRAM_EXAMPLES.values(), 1):
        raw = b"GND" + bytes([flags]) + bytes.fromhex(sequence) + bytes([part, count]) + bytes.fromhex(payload)
        expected.append({"id": f"V{index}", "origin": "synthetic", "hex": raw.hex(" ").upper(), "flags": flags,
                         "sequence": sequence, "part": part, "count": count, "payload": payload})
    check(cases == expected, "UDP header fixtures")
    check(encode(CHILD).hex(" ").upper() == cases[0]["payload"], "the payload is not V1 of the structure page")
    rows = [f"| {v['id']} | {text} | `{v['hex']}` |" for v, text in zip(cases, DATAGRAM_EXAMPLES)]
    check(table_rows(section(page, "Examples"), "| ID | Datagram | Bytes |", "UDP header example") == rows, "UDP header examples differ from the page")


def search():
    page = (BASE / "specifications/search.md").read_text(encoding="utf-8")
    names = {}
    for root, heading in SEARCH_SECTIONS.items():
        # The table of names comes before any third-level heading.
        header = "| Path | What it says | Payload |" + (" Claims |" if root == "Q2" else "")
        rows = table_rows(section(page, heading).split("\n### ")[0], header, f"/{root}")
        found = [re.match(rf"\| (/{root}/[A-Za-z0-9]{{1,8}}) \| ", row) for row in rows]
        check(all(found), f"name in the table of /{root}")
        names[root] = [match[1] for match in found]
        check(len(set(names[root])) == len(names[root]), f"duplicate name in the table of /{root}")
    cases = json.loads((BASE / "tests/search.json").read_text(encoding="utf-8"))
    check([v["tree"]["name"] for v in cases] == ["QKR", "QKA", "Q2", "QA", "Q2"], "packets of the search examples")
    rows = [re.fullmatch(r"\| (V\d) \| [^|]+ \| `/(\w+)` \| `([0-9A-F ]+)` \|", row) for row in table_rows(section(page, "Examples"), "| ID | Step | Packet | Bytes |", "search example")]
    check(all(rows) and len(rows) == len(cases), "search example rows")
    for index, (v, row) in enumerate(zip(cases, rows), 1):
        tree = v["tree"]
        check(v == {"id": f"V{index}", "origin": "synthetic", "hex": encode(tree).hex(" ").upper(), "tree": tree}, f"search fixture V{index}")
        check(row.groups() == (v["id"], tree["name"], v["hex"]), f"search example V{index} differs from the page")
        check({f"/{tree['name']}/{child['name']}" for child in tree["children"]} <= set(names[tree["name"]]), f"names in search example V{index}")
    # The search by hash seeks the file of the query hit.
    hit = json.loads((BASE / "tests/query-hit.json").read_text(encoding="utf-8"))[0]["tree"]
    file = next(child for child in hit["children"] if child["name"] == "H")
    sought = next(child["payload"] for child in file["children"] if child["name"] == "URN")
    check(cases[4]["tree"]["children"] == [{"name": "URN", "payload": sought}], "hash in the search example V5")
    cited = re.findall(r"^\| H\d+ \| .* \| History\. ([A-Z0-9]+), revision (\d+), sections? .*\. \|$", section(page, "What the wiki says"), re.M)
    check(len(cited) == len(re.findall(r"^\| H\d+ \|", page, re.M)), "search claim syntax")
    check({key for key, _ in cited} == SEARCH_KEYS and all([number] == list(source_revisions(key)) for key, number in cited), "revisions of the search claims")
    return names


def first_search():
    # One search over TCP: three packets are those of other pages, or differ from them
    # in one thing.
    page = (BASE / "specifications/first-search.md").read_text(encoding="utf-8")
    cases, searches, hits = (json.loads((BASE / f"tests/{name}.json").read_text(encoding="utf-8")) for name in ("first-search", "search", "query-hit"))
    check([v["tree"]["name"] for v in cases] == ["Q2", "QA", "Q2", "QH2", "QH2"], "packets of the first search")
    rows = []
    for index, v in enumerate(cases, 1):
        raw = encode(v["tree"]).hex(" ").upper()
        check(v == {"id": f"V{index}", "origin": "synthetic", "step": v["step"], "hex": raw, "tree": v["tree"]}, f"first search fixture V{index}")
        rows.append(f"| V{index} | {v['step']} | `/{v['tree']['name']}` | `{raw}` |")
    check(table_rows(section(page, "The packets"), "| ID | Step | Packet | Bytes |", "first search") == rows, "first search differs from the page")
    query, acknowledgement, forwarded, hit, passed = (v["tree"] for v in cases)
    keyed = searches[2]["tree"]
    check(query == {**keyed, "children": [child for child in keyed["children"] if child["name"] != "UDP"]}, "query of the first search")
    check(forwarded == query, "the hub sends the query that it received")
    check(acknowledgement == searches[3]["tree"] and hit == hits[0]["tree"], "acknowledgement or hit of the first search")
    check(hit["payload"].startswith("00 ") and passed == {**hit, "payload": "01" + hit["payload"][2:]}, "hop count of the first search")
    check(hit["payload"][3:] == query["payload"] == acknowledgement["payload"], "GUID of the first search")
    # The answering node is the one of the /LNI example, and the word is in the name of its file.
    neighbours = json.loads((BASE / "tests/neighbour-information.json").read_text(encoding="utf-8"))
    said, answered = ({child["name"]: child["payload"] for child in tree["children"]} for tree in (neighbours[0]["tree"], hit))
    check(all(said[name] == answered[name] for name in ("GU", "NA", "FW")), "the answering node of the first search")
    word = next(child["payload"] for child in query["children"] if child["name"] == "DN")
    result = next(child for child in hit["children"] if child["name"] == "H")
    file = next(child["payload"] for child in result["children"] if child["name"] == "DN")
    shared = section((BASE / "specifications/query-hash-tables.md").read_text(encoding="utf-8"), "Examples").partition("| ID | Packet | Bytes |")[0]
    check(word in file and f"| `{bytes.fromhex(word).decode()}` |" in shared, "the word of the first search")


def hub_list_request():
    page = (BASE / "specifications/hub-list-request.md").read_text(encoding="utf-8")
    first, second = section(page, "The answer: /KHLA").split("\nEach `NH` and each `CH` ")
    paths = [re.match(r"\| /KHLA/([A-Za-z0-9]{1,8}) \| ", row) for row in table_rows(first, "| Path | What it says | Payload | Claims |", "/KHLA")]
    inner = [re.match(r"\| ([A-Za-z0-9]{1,8}) \| ", row) for row in table_rows(second, "| Name | What it says | Payload |", "hub children")]
    check(all(paths) and all(inner), "names in a /KHLA")
    names = [match[1] for match in paths] + [f"{hub}/{match[1]}" for hub in ("NH", "CH") for match in inner]
    check(len(set(names)) == len(names), "duplicate name in a /KHLA")
    cases = json.loads((BASE / "tests/hub-list-request.json").read_text(encoding="utf-8"))
    check([v["tree"]["name"] for v in cases] == ["KHLR", "KHLA"], "packets of the hub list examples")
    rows = [re.fullmatch(r"\| (V\d) \| [^|]+ \| `/(\w+)` \| `([0-9A-F ]+)` \|", row) for row in table_rows(section(page, "Examples"), "| ID | Step | Packet | Bytes |", "hub list example")]
    check(all(rows) and len(rows) == len(cases), "hub list example rows")
    for index, (v, row) in enumerate(zip(cases, rows), 1):
        tree = v["tree"]
        check(v == {"id": f"V{index}", "origin": "synthetic", "hex": encode(tree).hex(" ").upper(), "tree": tree}, f"hub list fixture V{index}")
        check(row.groups() == (v["id"], tree["name"], v["hex"]), f"hub list example V{index} differs from the page")
        used = {child["name"] for child in tree["children"]} | {f"{child['name']}/{below['name']}" for child in tree["children"] for below in child.get("children", [])}
        check(used <= set(names), f"names in hub list example V{index}")
    # The page infers the form of the request: one child with the identifier, and no payload.
    identifiers = [[child for child in v["tree"]["children"] if child["name"] == "UKHLID"] for v in cases]
    check(all(len(found) == 1 for found in identifiers) and identifiers[0] == identifiers[1], "the two examples have the same identifier")
    check(set(identifiers[0][0]) == {"name", "payload"} and len(bytes.fromhex(identifiers[0][0]["payload"])) == 16, "identifier of 16 bytes")
    check(cases[0]["tree"] == {"name": "KHLR", "children": identifiers[0], "payload": ""}, "form of the request")
    cited = re.findall(r"^\| H\d+ \| .* \| History\. KHLA, revision (\d+), sections? .*\. \|$", section(page, "What the wiki says"), re.M)
    check(len(cited) == len(re.findall(r"^\| H\d+ \|", page, re.M)) and set(cited) == set(source_revisions("KHLA")), "revisions of the hub list claims")
    return names


def compare_hub_list(ordered, names):
    texts = {(str(number), stamp[:10]): text for stamp, number, text in ordered}
    for revision in source_revisions("KHLA").items():
        check(revision in texts, "KHLA source revision not in the export")
        check(re.findall(r"^\* /KHLA/([A-Za-z0-9/]+)", texts[revision], re.M) == names, "names that the wiki page KHLA lists")
    print("names inside a /KHLA: the wiki page lists the names in the tables")


def single_example(name, root, headings, keys):
    # A page with one example packet: the names in its tables.
    page = (BASE / f"specifications/{name}.md").read_text(encoding="utf-8")
    names = []
    for heading in headings:
        rows = table_rows(section(page, heading), "| Path | What it says | Payload | Claims |", f"/{root}")
        found = [re.match(rf"\| (/{root}(?:/[A-Za-z0-9]{{1,8}})+) \| ", row) for row in rows]
        check(all(found), f"name in a table of /{root}")
        names += [match[1] for match in found]
    check(len(set(names)) == len(names), f"duplicate name in the tables of /{root}")
    cases = json.loads((BASE / f"tests/{name}.json").read_text(encoding="utf-8"))
    rows = table_rows(section(page, "Example"), "| ID | Packet | Bytes |", f"/{root} example")
    check(len(cases) == len(rows) == 1, f"one example of a /{root}")
    tree = cases[0]["tree"]
    raw = encode(tree).hex(" ").upper()
    check(tree["name"] == root and cases[0] == {"id": "V1", "origin": "synthetic", "hex": raw, "tree": tree}, f"/{root} fixture")
    check(rows[0] == f"| V1 | `/{root}` | `{raw}` |", f"/{root} example differs from the page")
    cited = re.findall(r"^\| H\d+ \| .* \| History\. ([A-Z0-9]+), revision (\d+), sections? .*\. \|$", section(page, "What the wiki says"), re.M)
    check(len(cited) == len(re.findall(r"^\| H\d+ \|", page, re.M)), f"claim syntax on the page about /{root}")
    check({key for key, _ in cited} == keys and all(number in source_revisions(key) for key, number in cited), f"revisions of the claims about /{root}")
    return names, set(cited)


def compare_single(found, root, names, cited):
    for key, number in cited:
        title = {"ROUTE": "Node Route Cache and Addressed Packet Forwarding"}.get(key, key)
        texts = {(str(number), stamp[:10]): text for stamp, number, text in found[title]}
        revision = (number, source_revisions(key)[number])
        check(revision in texts, f"{key} source revision not in the export")
        for path in names if key == root else ():
            # The page PUSH names the child of any packet for addressing in a sentence.
            there = '"/?/TO"' in texts[revision] if path == "/PUSH/TO" else find_name(texts[revision], path)[0]
            check(there, f"{path} in revision {number} of the wiki page {root}")
    print(f"/{root}: the wiki page holds the names in the tables")


def answer_and_push():
    # The hit answers the example of a search, and the push goes from that searcher
    # to the node of the hit.
    query, hit, push = (json.loads((BASE / f"tests/{name}.json").read_text(encoding="utf-8")) for name in ("search", "query-hit", "push"))
    query, hit, push = query[2]["tree"], hit[0]["tree"], push[0]["tree"]
    value = lambda tree, name: next(bytes.fromhex(child["payload"]) for child in tree["children"] if child["name"] == name)
    check(bytes.fromhex(hit["payload"])[1:] == bytes.fromhex(query["payload"]), "the hit answers another search")
    check(push["children"][0]["name"] == "TO" and value(push, "TO") == value(hit, "GU"), "the push goes to another node")
    check(bytes.fromhex(push["payload"]) == value(query, "UDP")[:6], "the push gives another address")


# The fields of a /QHT: the name on the page, the name and the type in the wiki, the bytes.
QHT_RESET = [("Command", "BYTE command", 1), ("Size of the table in bits", "LONG table_size_in_entries", 4), ("Infinity", "BYTE infinity", 1)]
QHT_PATCH = [("Command", "BYTE command", 1), ("Number of this part", "BYTE fragment_no", 1), ("Number of parts", "BYTE fragment_count", 1), ("Compression", "BYTE compression", 1), ("Bits for each entry", "BYTE bits", 1)]


def query_hash_table():
    page = (BASE / "specifications/query-hash-tables.md").read_text(encoding="utf-8")
    # The example has two tables. The second one starts at its header.
    strings, header, packets = section(page, "Examples").partition("| ID | Packet | Bytes |")
    packets = header + packets
    for title, names in (("The reset", QHT_RESET), ("The patch", QHT_PATCH)):
        parts = re.findall(rf"(?ms)^### {title}$(.*?)(?=^##|\Z)", page)
        check(len(parts) == 1, f"section {title} of a /QHT")
        found = [re.match(r"\| (\d) \| ([^|]+) \| ", row) for row in table_rows(parts[0], "| Size in bytes | Field | Value |", f"fields of a /QHT: {title}")]
        check(all(found) and [(match[2], int(match[1])) for match in found] == [(name, size) for name, _, size in names], f"fields of a /QHT: {title}")
    full = set()
    for row in table_rows(strings, "| String | Word hash | Byte | Bit |", "/QHT strings"):
        match = re.fullmatch(r"\| `([!-~]+)` \| (\d+) \| (\d+) \| ([0-7]) \|", row)
        check(match, "string row of the query hash table")
        value = word_hash(match[1].lower(), 20)[2]
        check([value, value >> 3, value & 7] == [int(n) for n in match.groups()[1:]], f"word hash of {match[1]}")
        full.add(value)
    cases = json.loads((BASE / "tests/query-hash-tables.json").read_text(encoding="utf-8"))
    rows = table_rows(packets, "| ID | Packet | Bytes |", "/QHT examples")
    check(len(cases) == len(rows) == 2, "two examples of a /QHT")
    for number, (case, row, form) in enumerate(zip(cases, rows, ("a reset", "a patch")), 1):
        raw = encode(case["tree"]).hex(" ").upper()
        check(case == {"id": f"V{number}", "origin": "synthetic", "hex": raw, "tree": {"name": "QHT", "payload": case["tree"]["payload"]}}, f"/QHT fixture V{number}")
        check(row == f"| V{number} | `/QHT`, {form} | `{raw}` |", f"/QHT example V{number} differs from the page")
    reset, patch = (bytes.fromhex(case["tree"]["payload"]) for case in cases)
    check(reset == b"\0" + (2**20).to_bytes(4, "little") + b"\1", "payload of the reset")
    check(patch[:5] == bytes([1, 1, 1, 1, 1]), "start of the patch")
    stream = zlib.decompressobj()
    data = stream.decompress(patch[5:])
    check(stream.eof and not stream.unused_data, "end of the compressed patch")
    check(len(data) == 2**20 // 8, "size of the patch")
    check({8 * i + bit for i, byte in enumerate(data) if byte for bit in range(8) if byte >> bit & 1} == full, "bits of the patch")
    cited = re.findall(r"^\| H\d+ \| .* \| History\. ([A-Z0-9]+), revision (\d+), sections? .*\. \|$", section(page, "What the wiki says"), re.M)
    check(len(cited) == len(re.findall(r"^\| H\d+ \|", page, re.M)), "claim syntax on the page about /QHT")
    check(set(cited) == {("QHT", "2899"), ("WORDHASH", "85162")} and all(number in source_revisions(key) for key, number in cited), "revisions of the claims about /QHT")


def neighbour_information():
    # The children in the two tables, in the order of the page.
    page = (BASE / "specifications/neighbour-information.md").read_text(encoding="utf-8")
    names = {}
    for root, heading in (("LNI", "The sender itself: /LNI"), ("KHL", "Other hubs: /KHL")):
        rows = table_rows(section(page, heading), "| Path | What it says | Payload | Claims |", f"/{root}")
        found = [re.match(rf"\| (/{root}/[A-Z]{{1,3}}) \| ", row) for row in rows]
        check(all(found), f"name in the table of /{root}")
        names[root] = [match[1] for match in found]
    cases = json.loads((BASE / "tests/neighbour-information.json").read_text(encoding="utf-8"))
    rows = table_rows(section(page, "Examples"), "| ID | Packet | Bytes |", "/LNI and /KHL examples")
    check(len(cases) == len(rows) == 2, "two examples of /LNI and /KHL")
    for number, (case, row, root) in enumerate(zip(cases, rows, names), 1):
        raw = encode(case["tree"]).hex(" ").upper()
        check(case == {"id": f"V{number}", "origin": "synthetic", "hex": raw, "tree": case["tree"]}, f"/{root} fixture")
        check(row == f"| V{number} | `/{root}` | `{raw}` |", f"/{root} example differs from the page")
        check(case["tree"]["name"] == root, f"root of the /{root} example")
        check({f"/{root}/{child['name']}" for child in case["tree"]["children"]} <= set(names[root]), f"child in the example of a /{root}")
        below = {f"/{root}/{child['name']}/{name['name']}" for child in case["tree"]["children"] for name in child.get("children", [])}
        check(below <= set(KHL_NAMES), f"name below a child in the example of a /{root}")
    cited = re.findall(r"^\| H\d+ \| .* \| History\. ([A-Z0-9]+), revision (\d+), sections? .*\. \|$", section(page, "What the wiki says"), re.M)
    check(len(cited) == len(re.findall(r"^\| H\d+ \|", page, re.M)), "claim syntax on the page about /LNI and /KHL")
    check(set(cited) == {("LNI", "85146"), ("KHL", "2895"), ("HUBCACHE", "1644")} and all(number in source_revisions(key) for key, number in cited), "revisions of the claims about /LNI and /KHL")
    return names


def compare_neighbour_information(found, names):
    for root, number in (("LNI", "85146"), ("KHL", "2895")):
        text = {str(revision): text for _, revision, text in found[root]}[number]
        check(re.findall(rf"^\* (/{root}/[A-Z]+) - ", text, re.M) == names[root], f"names that the wiki page {root} lists")
    dated = {(str(number), stamp[:10]) for stamp, number, _ in found["Known Hub Cache and Hub Cluster Cache"]}
    check(set(source_revisions("HUBCACHE").items()) <= dated, "HUBCACHE source revision not in the export")
    print("names inside a /LNI and a /KHL: the wiki pages list the names in the tables")


def compare_search(found, names):
    for root, paths in names.items():
        texts = {(str(number), stamp[:10]): text for stamp, number, text in found[root]}
        for revision in source_revisions(root).items():
            check(revision in texts, f"{root} source revision not in the export")
            listed = re.findall(rf"^\* (/{root}/[A-Za-z0-9]+)", texts[revision], re.M)
            check(listed == paths, f"names that the wiki page {root} lists")
    print("packets of a search: the wiki pages list the names in the tables")


def ping_pong():
    page, writers = writer_table("framing", "What the inspected writers put in the children", "Encoder", PING_LISTED + PING_UNLISTED, "specifications")
    paths = sorted(PING_LISTED + PING_UNLISTED)
    check(writers == [(path, key) for path, keys in PING_CLIENTS.items() for key in keys], "ping-pong writers")
    # The first table points to every row about a name, and to the wiki's claim.
    named = []
    for row in table_rows(section(page, "Names inside a ping and a pong"), "| Path | Payload | From |", "ping-pong names"):
        match = re.fullmatch(r"\| (/P[IO]/[A-Z]+) \| [^|\s][^|]* \| (?:(H[12]), )?(W\d+(?:, W\d+)*) \|", row)
        check(match, "ping-pong name row syntax")
        path, claim, cited = match.groups()
        named.append(path)
        check(claim == ({"/PI": "H1", "/PO": "H2"}[path[:3]] if path in PING_LISTED else None), f"ping-pong claim for {path}")
        listed = [f"W{index}" for index, (written, _) in enumerate(writers, 1) if written == path]
        check(cited == ", ".join(listed), f"ping-pong rows for {path}")
    check(named == paths, "ping-pong names")
    for claim, key, names in (("H1", "PI", PING_LISTED[:2]), ("H2", "PO", PING_LISTED[2:])):
        cited = " and ".join(", ".join(rf"\*{name}\*" for name in ("Children", *names)).rsplit(", ", 1))
        found = re.findall(rf"^\| {claim} \| The page \*{key}\* lists .* \| History\. {key}, revision (\d+), sections {cited}\. \|$", page, re.M)
        check(found == list(source_revisions(key)), f"ping-pong claim {claim}")
        line = next(line for line in page.splitlines() if line.startswith(f"| {claim} |"))
        check(set(re.findall(r"`(/P[IO]/[A-Z]+)`", line)) == set(names), f"ping-pong names in {claim}")
    absent = [", ".join(f"`{path[4:]}`" for path in PING_UNLISTED if path.startswith(root)) for root in ("/PI/", "/PO/")]
    absent = [" and ".join(text.rsplit(", ", 1)) for text in absent]
    claim = f"| H3 | The page *PI* does not hold the names {absent[0]}, and the page *PO* does not hold the names {absent[1]}. | History. PI and PO, every revision in the 2023 export. |"
    check(page.count(f"\n{claim}\n") == 1, "ping-pong claim H3")
    sources = "\n".join(re.findall(r"^\| [A-Z]\d+ \| .* \| (History\. .*) \|$", page, re.M))
    cited = re.findall(r"\b([A-Z0-9]+), revision (\d+), ", sources)
    check(re.findall(r"^\| (H\d+) \| ", page, re.M) == ["H1", "H2", "H3", "H4", "H5"], "claims about the wiki on the ping and pong page")
    check({key for key, _ in cited} == {"FRAME", "PI", "PO"} and all(number in source_revisions(key) for key, number in cited), "revisions of the claims on the ping and pong page")
    rows = []
    cases = json.loads((BASE / "tests/ping-pong.json").read_text(encoding="utf-8"))
    check(len(cases) == len(PING_EXAMPLES), "ping-pong example count")
    for index, v in enumerate(cases, 1):
        key = f"ping-pong example V{index}"
        root = synthetic_tree(v, index, key)
        children = [f"/{root['name']}/{child['name']}" for child in root["children"]]
        check(children == PING_EXAMPLES[index - 1], f"{key} names")
        for path, child in zip(children, root["children"]):
            payload = EXAMPLE_HOST if path == "/PI/UDP" else b""
            check(child["payload"] == payload.hex(" ").upper(), f"{key} payload")
        rows.append(f"| {v['id']} | {', '.join(children)} | `{v['hex']}` |")
    check(table_rows(section(page, "Examples"), "| ID | Children | Bytes |", "ping-pong example") == rows, "ping-pong examples differ from the page")


def compare_ping_pong(found):
    for key in ("PI", "PO"):
        texts = {str(number): text for _, number, text in found[key]}
        for number in source_revisions(key):
            check(number in texts, f"{key} source revision not in the export")
            for path in PING_LISTED:
                if path.startswith(f"/{key}/"):
                    check(find_name(texts[number], path) == (True, True), f"{path} in revision {number}")
        for path in PING_UNLISTED:
            if path.startswith(f"/{key}/"):
                word = rf"(?<![a-zA-Z0-9]){path[4:]}(?![a-zA-Z0-9])"
                check(not any(re.search(word, text) for text in texts.values()), f"the name of {path} is in the wiki page {key}")
    print("names inside a ping and a pong: listed and absent as the page says")


def khl():
    page, writers = writer_table("khl", "What the inspected writers put in them", "Encoder", KHL_NAMES, first=14)
    listed = [(path, key) for path, (_, _, keys) in KHL_NAMES.items() for key in keys]
    check(writers == [pair for pair in listed if pair[1] != "SHAREAZA"] + [pair for pair in listed if pair[1] == "SHAREAZA"], "khl writers")
    # The first table points to the wiki's claim and to every row about a name.
    named = []
    for row in table_rows(section(page, "Names"), "| Path | Wiki heading | Payload | From |", "khl names"):
        match = re.fullmatch(r"\| (/KHL(?:/[A-Z]+)+) \| ([\w ]+) \| [^|\s][^|]* \| (H\d), (W\d+(?:, W\d+)*) \|", row)
        check(match, "khl name row syntax")
        path, heading, claim, cited = match.groups()
        named.append(path)
        check(path in KHL_NAMES and (heading, claim) == KHL_NAMES[path][:2], f"khl heading or claim for {path}")
        listed = [f"W{index}" for index, (written, _) in enumerate(writers, 1) if written == path]
        check(cited == ", ".join(listed), f"khl rows for {path}")
    check(named == list(KHL_NAMES), "khl names")
    revisions = list(source_revisions("KHL"))
    claims = re.findall(r"^- \*\*(H\d+)\.\*\* .* \(source KHL, revision (\d+), [^()]+\)\.$", page, re.M)
    check(len(revisions) == 1 and claims == [(f"H{index}", revisions[0]) for index in range(1, 5)], "khl claims")
    check(len(re.findall(r"\*\*H\d+\.\*\*", page)) == len(re.findall(r"\brevision \d", page)) == len(claims), "khl claim or revision outside the list")
    cases = json.loads((BASE / "tests/khl.json").read_text(encoding="utf-8"))
    check(len(cases) == len(KHL_EXAMPLES), "khl example count")
    rows = []
    for index, (v, (path, payload)) in enumerate(zip(cases, KHL_EXAMPLES.items()), 1):
        key = f"khl example V{index}"
        tree = synthetic_tree(v, index, key)
        check(tree == {"name": path.rpartition("/")[2], "payload": payload.hex(" ").upper()}, f"{key} name or payload")
        rows.append(f"| {v['id']} | {path} | `{v['hex']}` |")
    check(table_rows(section(page, "Examples"), "| ID | Child | Bytes |", "khl example") == rows, "khl examples differ from the page")


def compare_khl(ordered):
    texts = {(str(number), stamp[:10]): text for stamp, number, text in ordered}
    for revision in source_revisions("KHL").items():
        check(revision in texts, "KHL source revision not in the export")
        text = re.sub(r"(?s)<!--.*?-->", "", texts[revision])
        for path, (heading, _, _) in KHL_NAMES.items():
            check(find_name(text, path) == (True, True), f"{path} in revision {revision[0]}")
            check(len(re.findall(rf"^=+ {path} - {heading} =+[ \t]*$", text, re.M)) == 1, f"heading of {path} in revision {revision[0]}")
    print("names inside a /KHL: listed, under the headings that the page gives")


def tls():
    # The revisions that the page gives for each path of the TLS child.
    page, writers = writer_table("tls", "What the inspected writers put in it", "Condition", TLS_PATHS)
    check(writers == [(path, "GTKG") for path in TLS_PATHS], "tls names or client")
    written = table_rows(section(page, "What the inspected writers put in it"), WRITERS_HEADER, "tls")
    check(all(row.split(" | ")[3] == "Empty" for row in written), "tls writer payload")
    rows = [f"| {path} | Empty | {', '.join(dict.fromkeys(claims))}, W{index} |" for index, (path, claims) in enumerate(TLS_PATHS.items(), 1)]
    check(table_rows(section(page, "Payload"), "| Path | Payload | From |", "tls names") == rows, "tls names differ from the writers or the claims")
    claim_line = rf"^- \*\*(H\d+)\.\*\* (.*) \(source ([A-Z0-9]+), revision {REVISION}, section \*([\w/]+)\*\)\.$"
    cited = {claim: (body, key, (number, date), part) for claim, body, key, number, date, part in re.findall(claim_line, page, re.M)}
    check(list(cited) == re.findall(r"\*\*(H\d+)\.\*\*", page) == sorted({claim for claims in TLS_PATHS.values() for claim in claims}), "tls claims")
    check(len(re.findall(r"\brevision \d", page)) == len(cited), "tls revision outside its claim")
    revisions = {}
    for path, claims in TLS_PATHS.items():
        for claim in claims:
            body, key, revision, part = cited[claim]
            check(re.findall(r"`(/\w+/TLS)`", body) == [path], f"tls path of {claim}")
            check(part == (path if claim == claims[1] else "Children"), f"tls section of {claim}")
            check(path == f"/{key}/TLS" and revision in source_revisions(key).items(), f"tls source of {claim}")
        revisions[path] = tuple(cited[claim][2] for claim in claims)
    check({revisions["/PUSH/TLS"][0]} == set(source_revisions("PUSH").items()), "PUSH source revision that no page cites")
    cases = json.loads((BASE / "tests/tls.json").read_text(encoding="utf-8"))
    check(len(cases) == 1, "tls example count")
    check(synthetic_tree(cases[0], 1, "tls example V1") == {"name": "TLS", "payload": ""}, "tls example name or payload")
    check(table_rows(section(page, "Example"), "| ID | Child | Bytes |", "tls example") == [f"| V1 | TLS | `{cases[0]['hex']}` |"], "tls example differs from the page")
    return revisions


def word_hash(word, bits):
    # The steps of specifications/word-hash.md, for a lower-case ASCII string or for
    # the bytes of a word.
    number = 0
    for position, byte in enumerate(word if isinstance(word, bytes) else word.encode("ascii")):
        number ^= byte << 8 * (position % 4)
    product = number * 0x4F1BBCDC % 2**32
    return number, product, product >> 32 - bits


def low_bytes(word):
    # The lowest 8 bits of each UTF-16 unit.
    return word.encode("utf-16-le")[::2]


def without_accents(word):
    letters = unicodedata.normalize("NFKD", word)
    return unicodedata.normalize("NFC", "".join(c for c in letters if unicodedata.category(c) != "Mn"))


# The bytes that go into step 2 for a word with letters outside ASCII.
WORD_FORMS = {"UTF-16": low_bytes, "UTF-8": lambda word: word.encode("utf-8"), "no accents": lambda word: low_bytes(without_accents(word))}


def word_hash_page():
    page = (BASE / "specifications/word-hash.md").read_text(encoding="utf-8")
    vectors = json.loads((BASE / "tests/word-hash.json").read_text(encoding="utf-8"))
    check(vectors, "word hash vectors")
    # The rows of the three tables: words, strings with capitals, words in a form.
    words, strings, forms = rows = [], [], []
    for index, v in enumerate(vectors, 1):
        key = f"word hash vector V{index}"
        formed = {"form", "bytes"} if "form" in v else set()
        check(set(v) == {"id", "origin", "word", "bits", "number", "product", "result"} | formed and v["id"] == f"V{index}", key)
        check(v["origin"] == "synthetic", f"{key} origin")
        check(type(v["bits"]) is int and v["bits"] in WORD_HASH_VECTOR_BITS, f"{key} bits")
        if formed:
            check(not v["word"].isascii() and v["word"] == v["word"].lower() == unicodedata.normalize("NFC", v["word"]) and v["form"] in WORD_FORMS, f"{key} word")
            raw = WORD_FORMS[v["form"]](v["word"])
            check(v["bytes"] == raw.hex(" ").upper(), f"{key} bytes")
        else:
            check(re.fullmatch(r"(?=.*[A-Za-z])[a-z0-9]+|[!-_a-{}~]*[A-Z][!-_a-{}~]*", v["word"]), f"{key} word")
            raw = v["word"].lower()
        number, product, result = word_hash(raw, v["bits"])
        check(type(v["result"]) is int and (v["number"], v["product"], v["result"]) == (f"0x{number:08X}", f"0x{product:08X}", result), f"{key} value")
        if formed:
            forms.append(f"| {v['id']} | `{v['word']}` | {v['form']} | `{v['bytes']}` | {v['bits']} | {result} |")
        else:
            (words if v["word"] == raw else strings).append(f"| {v['id']} | `{v['word']}` | `{v['number']}` | `{v['product']}` | {v['bits']} | {result} |")
    check(all(rows), "word hash table without a vector")
    check(len({(v["word"], v["bits"], v.get("form")) for v in vectors}) == len(vectors), "word hash vector repeated")
    header = ["| ID | Word | After step 2 | After step 3 | *n* | Result |", "|---|---|---|---|---|---|"]
    capitals = [header[0].replace("Word", "String"), header[1]]
    check([line for line in section(page, "Vectors").splitlines() if "|" in line] == header + words + capitals + strings, "word hash vectors differ from the page")
    check(table_rows("| ID" + section(page, "Letters outside ASCII").partition("| ID")[2], "| ID | Word | Form | Bytes for step 2 | *n* | Result |", "forms of a word") == forms, "forms of a word differ from the page")
    check(len(re.findall(r"^\| V\d", page, re.M)) == len(vectors), "word hash vector outside its section")
    check(page.count("\n3. Multiply the number by `0x4F1BBCDC` and keep the low 32 bits of the product.\n") == 1, "word hash step 3")
    check(re.findall(r"^\| ([HS]\d+) \|", page, re.M) == [*(f"S{number}" for number in range(1, 10)), "H1", "H2", "H3"], "claims on the word hash page")
    first, last = sorted(source_revisions("WORDHASH"), key=int)
    for claim in ("H1", "H2", "H3"):
        evidence = rf"History\. WORDHASH, revisions {first} and {last}, section \*Word Hashing\*\."
        check(len(re.findall(rf"^\| {claim} \| [^|\n]+ \| {evidence}[^|\n]* \|$", page, re.M)) == 1, f"word hash claim {claim}")
    pins = client_pins()
    clients = ("GTKG", "GNUCDNA", "SHAREAZA", "SHAREAZA", "G2CD", "QUAZAA", "GTKG", "GNUCDNA", "SHARELIN")
    for claim, key in ((f"S{number}", key) for number, key in enumerate(clients, 1)):
        evidence = rf"Source\. {key}, commit `{pins[key]}`, `[^`|\s]+`, `[^`|\s]+`"
        check(len(re.findall(rf"^\| {claim} \| [^|\n]+ \| {evidence}[^|\n]* \|$", page, re.M)) == 1, f"word hash claim {claim}")


def client_table():
    # Each client key with the name of the client and the pinned commit.
    sources = (BASE / "sources.md").read_text(encoding="utf-8")
    clients = {}
    for row in table_rows(section(sources, "Client source code"), "| Key | Client | Repository | Commit read |", "client source"):
        match = re.fullmatch(r"\| ([A-Z0-9]+) \| ([\w-]+)[^|]* \| [^|]+ \| `([0-9a-f]{40})` of \d{4}-\d\d-\d\d \|", row)
        check(match, "client source row syntax")
        key, name, commit = match.groups()
        check(key not in clients, f"client source row {key} repeated")
        clients[key] = (name, commit)
    return clients


def client_pins():
    return {key: commit for key, (_, commit) in client_table().items()}


def vendors():
    # A row of the first table is read at the commit pinned for its client, a
    # row of the second at another commit of that client. Whether the commit
    # holds the definition is for a reviewer: this script has no clone.
    pins = client_pins()
    page = (BASE / "identifiers/vendors.md").read_text(encoding="utf-8")
    symbols = r"`[^`|]+`, `[^`|]+`(?: and `[^`|]+`)*"
    rows, tabled = set(), 0
    for heading, pinned in (("Codes at the catalogued commits", True), ("Codes at other commits", False)):
        tables = re.findall(r"(?:^\|.*\n?)+", section(page, heading), re.M)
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


def writer_table(slug, heading, label, paths, folder="identifiers", first=None):
    # The rows of the table of writers in a section, as pairs of path and client.
    # citations() checks that each commit is the pinned one.
    page = (BASE / f"{folder}/{slug}.md").read_text(encoding="utf-8")
    if folder == "identifiers":
        only_tables_in(page, HIT_SECTIONS.get(slug, [heading]), slug)
    clients = client_table()
    symbol = r"`[^`|\s][^`|]*`"
    symbols = f"{symbol}, {symbol}(?: and {symbol})*"
    writers = []
    for index, row in enumerate(table_rows(section(page, heading), WRITERS_HEADER, slug), 1):
        match = re.fullmatch(rf"\| W{index} \| ({'|'.join(paths)}) \| ([\w-]+) \| [^|\s][^|]* \| ([A-Z0-9]+), commit `[0-9a-f]{{40}}`, {symbols}\. {label}: {symbols} \|", row)
        check(match, f"{slug} row W{index} syntax")
        path, client, key = match.groups()
        check(key in clients and clients[key][0] == client, f"{slug} row W{index} names another client than its source")
        writers.append((path, key))
    # Rows that came later follow the first ones, because an identifier keeps its meaning.
    parts = [writers[:first], writers[first:]] if first else [writers]
    check(len(set(writers)) == len(writers) and all(part == sorted(part) for part in parts), f"{slug} rows out of order or repeated")
    check(set(re.findall(r"\bW\d+\b", page)) == set(re.findall(r"^\| (W\d+) \|", page, re.M)), f"{slug} claim without a row")
    return page, writers


def compare_urn(ordered):
    texts = [text for _, number, text in ordered if number == 85152]
    check(len(texts) == 1, "hash in a hit: revision not in the export")
    parts = re.findall(r"(?ms)^=+ /QH2/H/URN - [^=\n]+ =+[ \t]*$(.*?)(?=^=+ /?QH2/|\Z)", texts[0])
    check(len(parts) == 1, "hash in a hit: wiki section")
    lines = re.findall(r"^\* ('''.+''') - (.+)$", parts[0], re.M)
    found = [(tuple(re.findall(r"'''(.+?)'''", strings)), [int(size) for size in re.findall(r"(\d+) bytes", rest)]) for strings, rest in lines]
    check(found == list(URN_HASHES.items()), "hash in a hit: strings or sizes in the wiki")
    print("hash in a hit: strings and sizes found in the cited revision")


def uptime():
    # The revisions that the page gives for /LNI/UP, and its table of writers.
    page, _ = writer_table("node-uptime", "What the inspected writers put in it", "Encoder", ("/LNI/UP", "/QH2/UP"))
    first = []
    for claim, verb in (("H1", "lists"), ("H2", "describes")):
        found = re.findall(rf"^- \*\*{claim}\.\*\* The (?:page \*LNI\*|wiki) {verb} `/LNI/UP`.* \(source LNI, revision {REVISION}\)\.$", page, re.M)
        check(len(found) == 1, f"uptime claim {claim}")
        first += found
    check(first[0][1] <= first[1][1], "uptime described before it is listed")
    check(len(re.findall(r"\brevision \d", page)) == len(first), "uptime revision outside its claim")
    absent = r"^- \*\*H3\.\*\* The page \*QH2\* does not list a child `UP` of `/QH2` \(source QH2, every revision in the 2023 export\)\.$"
    check(len(re.findall(absent, page, re.M)) == 1, "uptime claim H3")
    catalogued = source_revisions("LNI")
    check(set(first) <= set(catalogued.items()), "uptime revision not in the LNI source row")
    vendor = re.findall(r"^- \*\*V1\.\*\* .* \(source LNI, revision (\d+), section `/LNI/V`\)\.$", (BASE / "identifiers/vendors.md").read_text(encoding="utf-8"), re.M)
    check(len(vendor) == 1, "vendor claim V1")
    tls_child = re.findall(r"\(source LNI, revision (\d+) ", (BASE / "identifiers/tls.md").read_text(encoding="utf-8"))
    check({number for number, _ in first} | set(vendor) | set(tls_child) == set(catalogued), "LNI source revision that no page cites")
    return tuple(first)


def citations():
    # A commit is cited as "KEY, commit `<full hash>`", with the client key of
    # the catalogue and the commit pinned for it. A source claim cites one or
    # names the claims whose commits it uses.
    pins = client_pins()
    count = 0
    for page in [*sorted((BASE / "specifications").rglob("*.md")), BASE / "identifiers/node-uptime.md", BASE / "identifiers/khl.md", BASE / "identifiers/tls.md", BASE / "identifiers/packets.md"]:
        for line in page.read_text(encoding="utf-8").splitlines():
            for token in re.findall(r"`([0-9a-fA-F]{7,})`", line) + re.findall(r"\bcommit\s+([^\s,.;]+)", line):
                check(re.fullmatch(r"`?[0-9a-f]{40}`?", token), "abbreviated or uppercase commit")
            check(not re.search(r"\b(?=[0-9a-fA-F]*[A-F])[0-9a-fA-F]{40}\b", line), "uppercase commit")
            cited = re.findall(r"\b[0-9a-f]{40}\b", line)
            paired = re.findall(r"\b([A-Z0-9]+), commit `([0-9a-f]{40})`", line)
            check(len(paired) == len(cited), "commit without its client key")
            check(all(commit == pins.get(key) for key, commit in paired), "commit not pinned for its client")
            cells = line.split(" | ")
            if line.startswith("| ") and len(cells) >= 3 and cells[-1].startswith("Source") and cells[-1] != "Source |" and line != WRITERS_HEADER:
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


def histories(path, titles):
    # The revisions of each page in time order, from the 2023 export only.
    revisions = {title: {} for title in titles}
    namespaced = False
    for _, page in ET.iterparse(path, events=("end",)):
        if page.tag.split("}")[-1] != "page":
            continue
        title = page.findtext("{*}title")
        if title in revisions:
            # Only the 2023 export gives a page its namespace.
            namespaced |= page.find("{*}ns") is not None
            for rev in page.findall("{*}revision"):
                revisions[title][rev.findtext("{*}id")] = (rev.findtext("{*}timestamp"), rev.findtext("{*}text") or "")
        page.clear()
    if not namespaced:
        return None
    return {title: sorted((stamp, int(number), text) for number, (stamp, text) in found.items()) for title, found in revisions.items()}


def compare_first(ordered, names):
    for name, expected in names.items():
        for index, label in enumerate(("listed", "described")):
            first = next(((str(number), stamp[:10]) for stamp, number, text in ordered if find_name(text, name)[index]), None)
            check(first == expected[index] or (index and expected[index] is None and first is None), f"{name} first {label} in {first}")


def compare_histories(path, hit, up, tls_child, programs, search_names, hub_names, singles, neighbour_names):
    found = histories(path, ("Browse Host", "CRAWLA", "CRAWLR", "HAW", "UPROC", "UPROD", "User Profile Challenge and Delivery", "KHL", "KHLA", "Known Hub Cache and Hub Cluster Cache", "LNI", "Node Route Cache and Addressed Packet Forwarding", "PI", "PO", "PUSH", "Q2", "QA", "QH2", "QHT", "QKA", "QKR", "Query Hash Tables", "Gnutella2-powered software"))
    if found is None:
        print("first revisions not compared: this is not the 2023 export")
        return
    check(all(found.values()), "wiki page missing from the export")
    names, added, first = hit
    compare_first(found["QH2"], first)
    compare_hit_names(found["QH2"], names, added)
    print("names in hits: first revisions found again")
    compare_urn(found["QH2"])
    compare_first(found["LNI"], {"/LNI/UP": up})
    print("uptime: first revisions found again")
    for path, first in tls_child.items():
        compare_first(found[path.split("/")[1]], {path: first})
    print("the TLS child: first revisions found again")
    compare_ping_pong(found)
    compare_khl(found["KHL"])
    compare_neighbour_information(found, neighbour_names)
    compare_search(found, search_names)
    compare_hub_list(found["KHLA"], hub_names)
    compare_other_packets(found)
    compare_browsing(found)
    for root, (paths, cited) in singles.items():
        compare_single(found, root, paths, cited)
    dated = {(str(number), stamp[:10]) for stamp, number, _ in found["LNI"]}
    check(set(source_revisions("LNI").items()) <= dated, "LNI source revision not in the export")
    sections = {(str(number), stamp[:10]): re.findall(r"(?ms)^== *Word Hashing *==$(.*?)(?=^==[^=]|\Z)", text) for stamp, number, text in found["Query Hash Tables"]}
    for number, date in source_revisions("WORDHASH").items():
        found_in = sections.get((number, date), [])
        check(len(found_in) == 1 and re.search(r"\b0x4F1BBCDC\b", found_in[0]), f"WORDHASH revision {number}")
    print("word hash: cited revisions found, with the multiplier")
    texts = {(str(number), stamp[:10]): text for stamp, number, text in found["QHT"]}
    for revision in source_revisions("QHT").items():
        fields = re.findall(r"^((?:BYTE|LONG) \w+);", texts.get(revision, ""), re.M)
        check(fields == [field for _, field, _ in QHT_RESET + QHT_PATCH], "fields of a /QHT in the wiki")
    print("/QHT: the wiki page has the fields of a reset and of a patch in the expected order")
    compare_software(found["Gnutella2-powered software"], programs)
    print("programs that the wiki names: revisions found again")


if __name__ == "__main__":
    titles = inventory()
    programs = software()
    packet_structure()
    data_types()
    connections()
    gwebcache()
    compression()
    download()
    tree_hash()
    metadata()
    routing()
    hub_or_leaf()
    udp_header()
    search_names = search()
    first_search()
    hub_names = hub_list_request()
    other_packets()
    client_packets()
    indexed = name_index(hub_names)
    described_roots()
    query_hash_table()
    neighbour_names = neighbour_information()
    singles = {
        "QH2": single_example("query-hit", "QH2", ("The node that sends the results", "What the node offers", "The results"), {"QH2"}),
        "PUSH": single_example("push", "PUSH", ("The packet: /PUSH",), {"PUSH", "ROUTE"}),
    }
    answer_and_push()
    claims_columns()
    examples()
    codes = vendors()
    up = uptime()
    hit = query_hit(singles["QH2"][0])
    ping_pong()
    khl()
    tls_child = tls()
    word_hash_page()
    cited = citations()
    print(f"{len(ROOTS)} listed roots, {len(titles)} page entries, programs that the wiki names, the structure of a packet with its examples, the common data types with their examples, the routes of the example, the header of a UDP datagram with its examples, the packets of a search with their examples, a first search over TCP, the request for hubs and its answer with their examples, a query hit with its names and its examples, a push, a query hash table, a /LNI and a /KHL with their examples, 6 synthetic vectors, 3 equivalent pairs, {indexed} paths in the index, {codes} vendor codes, uptime page, names inside a ping and a pong with their examples, names inside a /KHL with their examples, the TLS child with its example, word hash vectors, {cited} source claims OK")
    for filename in sys.argv[1:]:
        compare(filename, titles)
        compare_histories(filename, hit, up, tls_child, programs, search_names, hub_names, singles, neighbour_names)
