"""Aggregate local MediaWiki history counts. No editor names or page bodies in output.

python3 -I tools/count_wiki_dumps.py history.xml Gnutella2-20101023181035.xml
Pass trusted decompressed XML files, newest first. Comparisons cover shared
main-space titles, with exact UTC timestamp strings and decoded text hashes.
No network or third party packages.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from ipaddress import ip_address
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET


def address(value):
    try:
        ip_address(value)
    except ValueError:
        return False
    return True


def digest(path):
    h = sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def value(node, name):
    return node.findtext('{*}' + name, default='').strip()


def author(rev):
    c = rev.find('{*}contributor')
    if c is None or 'deleted' in c.attrib:
        return 'unknown', ''
    user, ip = value(c, 'username'), value(c, 'ip')
    if user:
        return 'user', user
    if ip == 'MediaWiki default':
        return 'default', ''
    if address(ip):
        return 'ip', str(ip_address(ip))
    return 'unknown', ''


def namespace_map(root):
    # Fallback for exports without page/ns or an English namespace table.
    names = {name.casefold(): i for i, name in enumerate([
        '', 'Talk', 'User', 'User talk', 'Gnutella2', 'Gnutella2 talk',
        'File', 'File talk', 'MediaWiki', 'MediaWiki talk', 'Template',
        'Template talk', 'Help', 'Help talk', 'Category', 'Category talk'])}
    for ns in root.findall('./{*}siteinfo/{*}namespaces/{*}namespace'):
        if ns.text and 'key' in ns.attrib:
            names[ns.text.casefold()] = int(ns.attrib['key'])
    return names


def load(path):
    root = ET.parse(path).getroot()
    spaces = namespace_map(root)
    pages = defaultdict(dict)
    seen = {}
    repeats = 0
    elements = root.findall('{*}page')
    if not elements:
        raise ValueError('No MediaWiki page elements found')
    for page in elements:
        title = value(page, 'title')
        if not title:
            raise ValueError('Missing title')
        ns = value(page, 'ns')
        prefix, colon, _ = title.partition(':')
        inferred = spaces.get(prefix.replace('_', ' ').casefold(), 0) if colon else 0
        key = (int(ns) if ns else inferred, title)
        rows = pages[key]
        for rev in page.findall('{*}revision'):
            rid, date = value(rev, 'id'), value(rev, 'timestamp')
            if not rid.isdigit() or not date:
                raise ValueError('Missing revision identity or timestamp')
            rid = int(rid)
            node = rev.find('{*}text')
            if node is None:
                node = rev.find("./{*}slots/{*}slot[@role='main']/{*}text")
            text = None if node is None or 'deleted' in node.attrib else node.text or ''
            row = (date, text, author(rev))
            if rid in seen:
                if seen[rid] != (key, row):
                    raise ValueError('Conflicting revision ID within export. Inspect locally.')
                repeats += 1
                continue
            seen[rid] = (key, row)
            rows[rid] = row
    if not seen:
        raise ValueError('No revisions found')
    main = {k: v for k, v in pages.items() if k[0] == 0}
    editors = Counter(a for _, (_, (_, _, a)) in seen.items())
    users = [s for kind, s in editors if kind == 'user']
    by_kind = Counter()
    for (kind, _), n in editors.items():
        by_kind[kind] += n
    latest = [max(rows.items(), key=lambda pair: (pair[1][0], pair[0]))[1][1]
              for rows in main.values() if rows]
    texts = [s for s in latest if s is not None]
    counts = {}
    for template in ('Packets', 'Root packet list'):
        pattern = r'\{\{\s*(?:Template:)?' + re.escape(template) + r'\s*(?=[}|])'
        hits = [len(re.findall(pattern, s)) for s in texts]
        counts[template] = {'occurrences': sum(hits), 'pages': sum(n > 0 for n in hits)}
    result = {
        'xml_sha256': digest(path), 'page_elements': len(elements),
        'titles': len(pages), 'main_titles': len(main),
        'talk_titles': sum(ns > 0 and ns % 2 == 1 for ns, _ in pages),
        'article_talk_except_main_page': sum(ns == 1 and t != 'Talk:Main Page' for ns, t in pages),
        'unique_revision_ids': len(seen), 'identical_repeated_records': repeats,
        'highest_revision_id': max(seen), 'main_revisions': sum(map(len, main.values())),
        'unavailable_texts': sum(r[1] is None for _, r in seen.values()),
        'distinct_usernames': len(users), 'valid_ip_usernames': sum(map(address, users)),
        'distinct_ip_contributors': sum(kind == 'ip' for kind, _ in editors),
        'ip_revisions': by_kind['ip'], 'mediawiki_default_ip_field': by_kind['default'],
        'unclassified_revisions': by_kind['unknown'],
        'main_latest_template_syntax': counts,
        'main_latest_wiki_table_markers': sum('{|' in s for s in texts),
        'main_latest_html_table_markers': sum(bool(re.search(r'<table\b', s, re.I)) for s in texts),
        'main_latest_unavailable': len(main) - len(texts),
    }
    return result, main


def compare(new, old):
    shared = new.keys() & old.keys()
    def index(pages, content=False):
        result = Counter()
        for key in shared:
            for stamp, text, _ in pages[key].values():
                if not content:
                    result[key, stamp] += 1
                elif text is not None:
                    result[key, stamp, sha256(text.encode()).digest()] += 1
        return result
    a, b = index(old), index(new)
    x, y = index(old, True), index(new, True)
    late = Counter(key for key, rows in new.items() for stamp, _, _ in rows.values()
                   if int(stamp[:4]) > 2010)
    return {
        'main_titles_only_2010': len(old.keys() - new.keys()),
        'main_titles_only_2023': len(new.keys() - old.keys()),
        '2010_rows_without_any_title_time_match': sum(n for k, n in a.items() if k not in b),
        '2010_unpaired_by_title_time_with_multiplicity': sum((a - b).values()),
        '2010_comparable_texts': sum(x.values()),
        'paired_title_time_text': sum((x & y).values()),
        '2010_texts_without_matching_title_time_text': sum((x - y).values()),
        '2023_main_revisions_after_2010': sum(late.values()),
        '2023_main_titles_edited_after_2010': len(late),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('history_2023', type=Path)
    parser.add_argument('export_2010', type=Path)
    args = parser.parse_args()
    n, new = load(args.history_2023)
    o, old = load(args.export_2010)
    print(json.dumps({'2023': n, '2010': o, 'comparison': compare(new, old)}, indent=2))


if __name__ == '__main__':
    main()
