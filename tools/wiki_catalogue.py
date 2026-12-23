"""Print the page table of archive/wiki.md, or check it.

python3 -I tools/wiki_catalogue.py history.xml Gnutella2-20101023181035.xml gnutella2_draft.htm [--check]
Pass trusted local copies of the sources that sources.md lists: the two
decompressed exports and the draft of 2003. The output holds titles, revision
IDs, dates and counts, with no editor name and no page text. No network or
third party packages.
"""
import argparse
import html
from pathlib import Path
import re
import sys
from urllib.parse import quote

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from count_wiki_dumps import load  # noqa: E402

PAGE = TOOLS.parent / "archive/wiki.md"
CAPTURES = "https://web.archive.org/web/*/http://g2.trillinux.org/index.php?title="
HEADER = ["| Page | Revisions in 2023 | Revisions in 2010 | First revision | Latest revision | In DRAFT |",
          "|---|---|---|---|---|---|"]


TAG = r"""</?[A-Za-z](?:[^<>"']|"[^"]*"|'[^']*')*>"""


def sequences(text):
    # Overlapping runs of eight words. Comments and tags are dropped, so they
    # do not end a run. A "<" that no letter follows is text, because the wiki
    # pages compare numbers. Wiki markup stays, link targets included.
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->|<[!?][^>]*>", " ", text)
    text = html.unescape(re.sub(TAG, " ", text))
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [tuple(words[i:i + 8]) for i in range(len(words) - 7)]


def table(new, old, draft):
    known = set(sequences(draft))
    lines = list(HEADER)
    for key in sorted(new.keys() | old.keys(), key=lambda key: key[1].casefold()):
        rid, (date, text, _) = max((new.get(key) or old[key]).items(), key=lambda row: (row[1][0], row[0]))
        if text is None:
            raise ValueError(f"revision {rid} has no text")
        runs = sequences(text)
        share = f"{100 * sum(run in known for run in runs) // len(runs)}%" if len(runs) >= 50 else "short"
        first = min(stamp for export in (new, old) for stamp, _, _ in export.get(key, {}).values())
        title = key[1].replace("\\", "\\\\")
        link = CAPTURES + quote(key[1].replace(" ", "_"), safe="")
        lines.append(f"| [{title}]({link}) | {len(new.get(key, {})) or 'none'} | {len(old.get(key, {})) or 'none'} "
                     f"| {first[:10]} | {rid} of {date[:10]} | {share} |")
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history_2023", type=Path)
    parser.add_argument("export_2010", type=Path)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--check", action="store_true", help="compare the table in archive/wiki.md")
    args = parser.parse_args()
    lines = table(load(args.history_2023)[1], load(args.export_2010)[1], args.draft.read_bytes().decode("cp1252", "replace"))
    if not args.check:
        print("\n".join(lines))
        return
    page = PAGE.read_text(encoding="utf-8")
    if page.count(HEADER[0]) != 1 or "\n\n" + "\n".join(lines) + "\n\n" not in page:
        sys.exit("the table in archive/wiki.md differs from the sources")
    print(f"{len(lines) - 2} catalogued pages OK")


if __name__ == "__main__":
    main()
