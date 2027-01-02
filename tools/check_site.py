"""Check the built site: its menu, its anchors, its diagrams, and that a page asks no other host for a file.

Run after a build: python3 -I tools/check_site.py _site
The menu of each page must link to every page of the site once, and mark that
page as the current one. An anchor must occur once on a page. A link into the site
must find its file and its anchor, in the same case. The row, item or paragraph
that declares a claim must have the identifier as its anchor and hold a link to
it. The next rows of the same claim have the link alone. Nothing else may have such
an anchor. A file that only sends the reader to the new address of a page must name a
page of the site, in its link too, and is in no menu. An HTML page, a style sheet or an SVG file must not name a file of
another host to load: a script, a style, a font, an image or a frame. Links that a
reader follows are free. The requests of assets/site.js are not checked.

Each diagram of a Markdown page must be on the built page, in the same order, as an image with a
text alternative, and each image under assets/diagrams/ must belong to one. Such an image is an
SVG file with a title, a description and a size. It holds no script, no HTML and no link.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin
import re
import sys
import xml.etree.ElementTree as ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_docs  # noqa: E402

HOST = "https://gnutella2-community.github.io"
BASEURL = "/gnutella2-spec/"
LOADING = {"src", "srcset", "imagesrcset", "poster", "data", "background", "xlink:href"}
# The values of rel that name an address and load nothing.
PLAIN_REL = {"canonical", "alternate", "license", "author"}
# G2 and Q2 are names, not identifiers.
IDENTIFIER = re.compile(r"(?!(?:G2|Q2)\b)[A-Z]-?[0-9]+")
CLAIM_HEADINGS = {"ID", "Claim"}
MOVED = re.compile(r'<meta http-equiv="refresh" content="0; url=([^"]+)">')
REMOTE = re.compile(r"(?:^|[\s,])(?:https?:)?//", re.I)
DIAGRAMS = "assets/diagrams/"
SVG = "{http://www.w3.org/2000/svg}"
# What an image of a diagram can be made of. A script, a link and HTML are not in the list.
DRAWN = {"svg", "g", "defs", "title", "desc", "style", "marker", "symbol", "filter", "feDropShadow", "linearGradient", "stop",
         "path", "rect", "line", "circle", "ellipse", "polygon", "polyline", "text", "tspan"}
REMOTE_CSS = re.compile(r"(?:url\(|@import)\s*[\"']?\s*(?:https?:)?//", re.I)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.menu, self.current, self.remote = [], [], []
        self.in_menu = self.in_style = False
        self.anchors, self.links, self.declared = [], [], []
        self.images, self.undrawn = [], 0
        # The first heading of the table, the number of cells in the row, and the
        # text since the tag that opened a cell, a list item or a paragraph.
        self.heading, self.cells, self.block, self.text = None, 0, "", ""
        # The anchor of the row, item or paragraph, and the last link in it.
        self.holder, self.link = None, None
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        values = {name: value or "" for name, value in attributes}
        if "id" in values:
            self.anchors.append(values["id"])
        if tag == "a":
            self.links.append(values.get("href", ""))
            self.link = values.get("href")
        if tag == "img":
            self.images.append((values.get("src", ""), values.get("alt", "")))
        self.undrawn += "language-mermaid" in values.get("class", "")
        if tag == "table":
            self.heading = None
        if tag == "tr":
            self.cells = 0
        if tag in {"tr", "li", "p"}:
            self.holder, self.link = values.get("id"), None
        if tag in {"th", "td", "li", "p"}:
            self.cells += tag in {"th", "td"}
            self.block, self.text = tag, ""
        elif tag == "strong" and not self.text.strip():
            self.block += " strong"
        if tag == "nav":
            self.in_menu = values.get("id") == "menu"
        if tag == "a" and self.in_menu:
            self.menu.append(values.get("href", ""))
            if values.get("aria-current") == "page":
                self.current.append(values.get("href", ""))
        self.in_style = tag == "style"
        loads = [value for name, value in values.items() if name in LOADING]
        if tag == "link" and values.get("rel", "").lower() not in PLAIN_REL:
            loads.append(values.get("href", ""))
        if tag in {"image", "use", "base"}:
            loads.append(values.get("href", ""))
        self.remote += [value for value in loads if REMOTE.search(value)]
        self.remote += REMOTE_CSS.findall(values.get("style", ""))

    def handle_endtag(self, tag):
        text = self.text.strip()
        if tag == "th" and self.cells == 1:
            self.heading = text
        if tag == "td" and self.cells == 1 and self.heading in CLAIM_HEADINGS:
            self.declared.append((text, self.holder, self.link))
        if tag == "strong" and self.block in {"li strong", "p strong"}:
            if text.endswith(".") and IDENTIFIER.fullmatch(text[:-1]):
                self.declared.append((text[:-1], self.holder, self.link))
            self.block = ""
        if tag == "nav":
            self.in_menu = False
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        self.text += data
        if self.in_style:
            self.remote += REMOTE_CSS.findall(data)


def problems(site):
    files, moved = [], {}
    for file in sorted(site.rglob("*.html")):
        if target := MOVED.search(file.read_text(encoding="utf-8")):
            moved[file] = target[1]
        else:
            files.append(file)
    address = {}
    for file in files:
        path = file.parent if file.name == "index.html" else file
        path = path.relative_to(site).as_posix().removeprefix(".")
        address[file] = BASEURL + path + ("/" if path and file.name == "index.html" else "")
    if not files:
        yield f"{site}: holds no page"
    pages = {address[file]: Page(file.read_text(encoding="utf-8")) for file in files}
    for file, target in moved.items():
        path, _, anchor = target.partition("#")
        new = pages.get(address.get((file.parent / path).resolve()))
        if new is None or anchor and anchor not in new.anchors:
            yield f"{file.relative_to(site)}: sends the reader to a missing address: {target}"
        page = Page(file.read_text(encoding="utf-8"))
        if page.links != [target]:
            yield f"{file.relative_to(site)}: its link is not the address to which it sends the reader: {page.links}"
        for value in page.remote:
            yield f"{file.relative_to(site)}: loads from another host: {value}"
    for file in files:
        page = pages[address[file]]
        for anchor in sorted({anchor for anchor in page.anchors if page.anchors.count(anchor) > 1}):
            yield f"{address[file]}: has the anchor {anchor} more than once"
        above = None
        for claim, holder, link in page.declared:
            if holder != (None if claim == above else claim):
                yield f"{address[file]}: the anchor of the claim {claim} is missing or misplaced"
            if link != f"#{claim}":
                yield f"{address[file]}: the claim {claim} has no link to itself"
            above = claim
        claims = {anchor for anchor in page.anchors if IDENTIFIER.fullmatch(anchor)}
        for anchor in sorted(claims - {claim for claim, _, _ in page.declared}):
            yield f"{address[file]}: the anchor {anchor} belongs to no claim"
        for link in page.links:
            path, _, anchor = urljoin(HOST + address[file], link).partition("#")
            if not path.startswith(HOST + BASEURL):
                continue
            path = unquote(path.removeprefix(HOST).partition("?")[0])
            if path.endswith("/index.html"):
                path = path.removesuffix("index.html")
            target = site / path.removeprefix(BASEURL)
            if path not in pages and not target.is_file():
                yield f"{address[file]}: links to a missing file: {link}"
            elif anchor and path in pages and unquote(anchor) not in pages[path].anchors:
                yield f"{address[file]}: links to a missing anchor: {link}"
        if sorted(page.menu) != sorted(address.values()):
            wrong = set(page.menu) ^ set(address.values()) or "a page twice"
            yield f"{address[file]}: the menu does not link to every page once: {wrong}"
        if page.current != [address[file]]:
            yield f"{address[file]}: the menu marks {page.current} as the current page"
        for value in page.remote:
            yield f"{address[file]}: loads from another host: {value}"
    for file in sorted([*site.rglob("*.css"), *site.rglob("*.svg")]):
        text = file.read_text(encoding="utf-8")
        found = REMOTE_CSS.findall(text) + (Page(text).remote if file.suffix == ".svg" else [])
        for value in found:
            yield f"{file.relative_to(site)}: loads from another host: {value}"


def svg_problems(file):
    text = file.read_text(encoding="utf-8")
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as error:
        yield f"is not valid XML: {error}"
        return
    for name in sorted({element.tag for element in root.iter()} - {SVG + name for name in DRAWN}):
        yield f"holds the element {name.removeprefix(SVG)}"
    for element in root.iter():
        for name, value in element.attrib.items():
            if name.lower().startswith("on") or name.endswith("href"):
                yield f"holds the attribute {name}"
    for target in sorted(set(re.findall(r"url\(\s*[\"']?([^)\"']*)", text, re.I))):
        if not target.startswith("#"):
            yield f"names a file to load: {target}"
    if "@import" in text.lower():
        yield "imports a style sheet"
    for name in ("title", "desc"):
        if not (root.findtext(SVG + name) or "").strip():
            yield f"has no {name}"
    box = root.get("viewBox", "").split()
    if root.tag != SVG + "svg" or len(box) != 4 or float(box[2]) <= 0 or float(box[3]) <= 0:
        yield "has no size"


def diagram_problems(site, sources):
    """Compare the built site with the diagrams of the Markdown pages in the folder sources."""
    expected = set()
    for page in sources.rglob("*.md"):
        path = page.relative_to(sources).with_suffix("")
        if path.name == "README":
            path = path.with_name("index")
        file = site / path.with_suffix(".html")
        names = check_docs.diagrams(page.read_text(encoding="utf-8"))[0]
        if not file.is_file():
            continue
        built = Page(file.read_text(encoding="utf-8"))
        if built.undrawn:
            yield f"{path}.html: holds {built.undrawn} diagrams that are not drawn"
        drawn = []
        for source, text in built.images:
            target = (file.parent / source).resolve()
            if target.is_relative_to(site / DIAGRAMS):
                drawn.append(target)
                if not text.strip():
                    yield f"{path}.html: the image has no text alternative: {source}"
        wanted = [site / DIAGRAMS / path / f"{name}.svg" for name in names]
        if drawn != wanted:
            yield f"{path}.html: shows the images {[image.name for image in drawn]}, not {[image.name for image in wanted]}"
        expected.update(wanted)
    found = {file for file in (site / DIAGRAMS).rglob("*") if file.is_file()}
    for file in sorted(expected - found):
        yield f"{file.relative_to(site)}: is missing"
    for file in sorted(found - expected):
        yield f"{file.relative_to(site)}: belongs to no diagram"
    for file in sorted(found & expected):
        for problem in svg_problems(file):
            yield f"{file.relative_to(site)}: {problem}"


if __name__ == "__main__":
    site = Path(sys.argv[1]).resolve()
    failures = [*problems(site), *diagram_problems(site, check_docs.BASE)]
    print("\n".join(failures) or "site OK")
    sys.exit(1 if failures else 0)
