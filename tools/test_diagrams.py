"""Test the drawing of diagrams, on a small site built with the layout of this one.

1. python3 -I tools/test_diagrams.py write <folder>
2. Build the folder with the site generator.
3. python3 -I tools/test_diagrams.py check <built folder>

The last step runs tools/diagrams/render.mjs, so it needs Node.js and the packages of
tools/diagrams. Nothing in the diagrams is about the protocol.
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading

BASE = Path(__file__).resolve().parents[1]
RENDER = BASE / "tools/diagrams/render.mjs"
sys.path.insert(0, str(BASE / "tools"))
import check_docs  # noqa: E402
import check_site  # noqa: E402
import test_claims  # noqa: E402

CAPTION = "**Diagram.** Worked example, synthetic. See [the section](#a-section)."
FIRST = """%% id: first
sequenceDiagram
  accTitle: A question and its answer
  accDescr: One node asks "why", and the other answers.
  participant A as Node A
  participant B as Node B
  A->>B: /X/Y & "Z": 50% <br>of the bytes > 0
  B->>A: An answer
"""
SECOND = """%% id: second
flowchart LR
  accTitle: A choice
  accDescr: The first box leads to the second.
  a["/X/Y"] --> b["Ö & é"]
"""
TEXT = "```text\nsequenceDiagram\n  A->>B: not a diagram\n```\n\n    %% id: indented\n\n````markdown\n```mermaid\n%% id: shown\n```\n````\n"

PAGES = {
    "README.md": f"# Start\n\n## A section\n\nNo diagram here.\n\n{TEXT}",
    "two.md": f"# Two\n\n## A section\n\n```mermaid\n{FIRST}```\n\n{CAPTION}\n\n{TEXT}\n```mermaid\n{SECOND}```\n\n{CAPTION}\n\nThe end.\n",
    # The same name as on the page above, in another folder.
    "deep/down/nested.md": f"# Nested\n\n## A section\n\n```mermaid\n{FIRST}```\n\n{CAPTION}\n",
    "CONTRIBUTING.md": "# Contributing\n",
    "LICENSES/README.md": "# Licences\n",
}

IMAGES = ["deep/down/nested/first.svg", "two/first.svg", "two/second.svg"]

# Pieces of the drawn pages and images.
HOLDS = {
    "two.html": ['src="assets/diagrams/two/first.svg"', 'src="assets/diagrams/two/second.svg"', "<p>The end.</p>",
                 'alt="A question and its answer. One node asks &#34;why&#34;, and the other answers."',
                 '<figcaption><strong>Diagram.</strong> Worked example, synthetic. See <a href="#a-section">the section</a>.</figcaption>',
                 "A-&gt;&gt;B: not a diagram", "%% id: indented"],
    "deep/down/nested.html": ['src="../../assets/diagrams/deep/down/nested/first.svg"'],
    "assets/diagrams/two/first.svg": ["/X/Y &amp; \"Z\": 50%", "of the bytes &gt; 0"],
    "assets/diagrams/two/second.svg": ["/X/Y", "Ö", "é"],
}

# A change to the built page two.html, and what render.mjs must report.
BROKEN = [
    ("B-&gt;&gt;A: An answer", "B-&gt;&gt;", "two.html: first: "),
    ("flowchart LR", "flowchart LR\n  [[[", "two.html: second: "),
    ("%% id: first", "%% first", "two.html: a diagram without an id"),
    ("%% id: second", "%% id: first", "two.html: first: EEXIST"),
    ("  accDescr: The first box leads to the second.\n", "", "two.html: second: accTitle or accDescr is missing"),
    ("<strong>Diagram.</strong>", "<strong>Picture.</strong>", "two.html: first: no caption follows"),
]

# A file of the drawn site, a change to it, and what check_site.py must report.
CHANGES = [
    ("two.html", 'src="assets/diagrams/two/first.svg"', 'src="assets/diagrams/two/second.svg"', "two.html: shows the images"),
    ("two.html", "The end.", '<code class="language-mermaid">x</code>', "holds 1 diagrams that are not drawn"),
    ("two.html", 'alt="A choice. The first box leads to the second."', 'alt=""', "has no text alternative"),
    ("assets/diagrams/two/first.svg", "</svg>", "", "is not valid XML"),
    ("assets/diagrams/two/first.svg", "</svg>", "<script/></svg>", "holds the element script"),
    ("assets/diagrams/two/first.svg", "</svg>", "<foreignObject/></svg>", "holds the element foreignObject"),
    ("assets/diagrams/two/first.svg", "<svg ", '<svg onload="x" ', "holds the attribute onload"),
    ("assets/diagrams/two/first.svg", "</style>", "a{fill:url(x.svg)}</style>", "names a file to load: x.svg"),
    ("assets/diagrams/two/first.svg", "</style>", "a{fill:URL(x.svg)}</style>", "names a file to load: x.svg"),
    ("assets/diagrams/two/first.svg", "</style>", "@import 'x'</style>", "imports a style sheet"),
    ("assets/diagrams/two/first.svg", "<desc", "<desc/><desc", "has no desc"),
    ("assets/diagrams/two/first.svg", "viewBox", "data-box", "has no size"),
]


def source(old="", new=""):
    page = f"```mermaid\n{FIRST}```\n\n{CAPTION}\n"
    assert old in page
    return page.replace(old, new, 1) if old else page


# Markdown, and the number of problems.
SOURCES = [
    (source(), 0),
    (TEXT, 0),
    (f"````markdown\n{source('**Diagram.**', 'x')}````\n", 0),
    (source() + "\n" + source("id: first", "id: third"), 0),
    (source() + "\n" + source(), 1),
    (source("id: first", "id: First"), 1),
    (source("  accTitle: A question and its answer\n"), 1),
    (source("  accDescr", "  Descr"), 1),
    (source("sequenceDiagram", "sequenceDiagram\n%%{init: {}}%%"), 1),
    (source("  B->>A", "  link A: Site @ https://example.org\n  B->>A"), 1),
    (source("An answer", "<b>An answer</b>"), 1),
    (source("An answer", "An answer, search#H1"), 1),
    (source("An answer", "An answer; another"), 1),
    (source("  B->>A", "  linked->>A: a name that starts like a command\n  B->>A"), 0),
    (source("sequenceDiagram", "pie"), 1),
    (source("  B->>A", '  A@{ img: "https://example.org/x.png" }\n  B->>A'), 1),
    (source("  B->>A", "  --\n  B->>A"), 1),
    (source("**Diagram.** ", ""), 1),
    (source("Worked example", "An example"), 1),
    (source("Worked example, synthetic", "Worked example"), 1),
    (source("(#a-section)", "(https://example.org)"), 1),
    (source("```mermaid", "~~~mermaid").replace("```\n", "~~~\n"), 1),
    (source("```mermaid", "``` mermaid"), 1),
]


def draw(site, output, script=RENDER):
    run = subprocess.run(["node", str(script), str(site), str(output)],
                         capture_output=True, text=True, timeout=120, env=os.environ)
    return run.returncode, run.stdout + run.stderr


def contents(folder):
    return {file.relative_to(folder): file.read_bytes() for file in folder.rglob("*") if file.is_file()}


def requests_made(folder, built, script):
    """Draw a diagram that names an image on this computer, and return the requests for it."""
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            requests.append(self.path)
            self.send_error(404)

        def log_message(self, *_):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    image = f'a@{{ img: "http://127.0.0.1:{server.server_port}/x.png", w: 50, h: 50 }}'
    draw(with_change(folder, built, "two.html", 'a["/X/Y"] --&gt;', f"{image}\n  a --&gt;"), folder / "out", script)
    server.shutdown()
    return requests


def without_block(folder):
    """Return a copy of render.mjs whose browser can load files from a network."""
    tools = folder / "tools/diagrams"
    tools.mkdir(parents=True)
    (tools / "node_modules").symlink_to(RENDER.parent / "node_modules")
    shutil.copytree(BASE / "assets", folder / "assets")
    text, count = re.subn(r', args: \["--host-resolver-rules=[^"]*"\]', "", RENDER.read_text(encoding="utf-8"))
    assert count == 1
    (tools / "render.mjs").write_text(text, encoding="utf-8")
    return tools / "render.mjs"


def with_change(folder, site, name, old, new):
    copy = Path(shutil.copytree(site, folder / "site"))
    text = (copy / name).read_text(encoding="utf-8")
    assert old in text, (name, old)
    (copy / name).write_text(text.replace(old, new, 1), encoding="utf-8")
    return copy


def problems(built):
    before = contents(built)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder).resolve()
        site, again, sources = folder / "drawn", folder / "again", folder / "sources"
        test_claims.write(sources, PAGES)
        code, text = draw(built, site)
        if code:
            yield f"render.mjs fails: {text}"
            return
        images = site / "assets/diagrams"
        found = sorted(file.relative_to(images).as_posix() for file in images.rglob("*.svg"))
        if found != IMAGES:
            yield f"render.mjs writes {found}"
        for name, pieces in HOLDS.items():
            text = (site / name).read_text(encoding="utf-8")
            for piece in pieces:
                if piece not in text:
                    yield f"{name}: does not hold {piece}"
        if (site / "index.html").read_bytes() != (built / "index.html").read_bytes():
            yield "render.mjs changes a page without diagrams"
        if before != contents(built):
            yield "render.mjs changes the built site"
        code, text = draw(built, again)
        if code or contents(site) != contents(again):
            yield "render.mjs writes another result the second time"
        if found := [*check_site.problems(site), *check_site.diagram_problems(site, sources)]:
            yield f"check_site.py reports {found}"
        if requests := requests_made(folder / "image", built, RENDER):
            yield f"render.mjs lets a diagram load {requests}"
        if not requests_made(folder / "image-control", built, without_block(folder / "control")):
            yield "the test for a diagram that loads an image proves nothing: no request arrives without the block either"
        for number, (old, new, report) in enumerate(BROKEN):
            work = folder / f"broken-{number}"
            code, text = draw(with_change(work, built, "two.html", old, new), work / "out")
            if not code or report not in text:
                yield f"render.mjs does not report {report!r} after {old!r} became {new!r}: {text}"
        for number, (name, old, new, report) in enumerate(CHANGES):
            copy = with_change(folder / f"change-{number}", site, name, old, new)
            found = list(check_site.diagram_problems(copy, sources))
            if not any(report in problem for problem in found):
                yield f"check_site.py does not report {report!r} after {old!r} became {new!r}: {found}"
        (site / "assets/diagrams/two/extra.svg").write_text("x", encoding="utf-8")
        (site / "assets/diagrams/two/second.svg").unlink()
        found = list(check_site.diagram_problems(site, sources))
        if [problem.partition(": ")[2] for problem in found] != ["is missing", "belongs to no diagram"]:
            yield f"check_site.py reports {found} for a missing and an extra image"
    for text, count in SOURCES:
        failures = check_docs.diagrams(text)[1]
        if len(failures) != count:
            yield f"check_docs.py reads {text!r} with {failures}"


if __name__ == "__main__":
    if sys.argv[1] == "write":
        test_claims.write(Path(sys.argv[2]), PAGES)
        sys.exit()
    failures = list(problems(Path(sys.argv[2]).resolve()))
    print("\n".join(failures) or "diagrams OK")
    sys.exit(1 if failures else 0)
