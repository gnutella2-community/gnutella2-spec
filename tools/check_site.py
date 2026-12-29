"""Check the built site: its menu, and that a page asks no other host for a file.

Run after a build: python3 -I tools/check_site.py _site
The menu of each page must link to every page of the site once, and mark that
page as the current one. An HTML page, a style sheet or an SVG file must not name
a file of another host to load: a script, a style, a font, an image or a frame.
Links that a reader follows are free. The requests of assets/site.js are not
checked.
"""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

BASEURL = "/gnutella2-spec/"
LOADING = {"src", "srcset", "imagesrcset", "poster", "data", "background", "xlink:href"}
# The values of rel that name an address and load nothing.
PLAIN_REL = {"canonical", "alternate", "license", "author"}
REMOTE = re.compile(r"(?:^|[\s,])(?:https?:)?//", re.I)
REMOTE_CSS = re.compile(r"(?:url\(|@import)\s*[\"']?\s*(?:https?:)?//", re.I)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.menu, self.current, self.remote = [], [], []
        self.in_menu = self.in_style = False
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        values = {name: value or "" for name, value in attributes}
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
        if tag == "nav":
            self.in_menu = False
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.remote += REMOTE_CSS.findall(data)


def problems(site):
    files = sorted(site.rglob("*.html"))
    address = {}
    for file in files:
        path = file.parent if file.name == "index.html" else file
        path = path.relative_to(site).as_posix().removeprefix(".")
        address[file] = BASEURL + path + ("/" if path and file.name == "index.html" else "")
    if not files:
        yield f"{site}: holds no page"
    for file in files:
        page = Page(file.read_text(encoding="utf-8"))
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


if __name__ == "__main__":
    failures = list(problems(Path(sys.argv[1])))
    print("\n".join(failures) or "site OK")
    sys.exit(1 if failures else 0)
