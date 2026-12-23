# Gnutella2 Protocol Reference

A community reference for Gnutella2 (G2) interoperability. It records what the historical standard says, what clients do, and which questions are open.

**Status.** Working draft. No page is reviewed yet. One client run is recorded.

## What this project does

The Gnutella2 standard was maintained on a wiki. The last edit in the known exports of that wiki dates from 2022, and its original hosts may not answer.

This project has three jobs, and each can progress without the others.

1. Preserve the sources: say which historical texts exist, where, and in which revision.
2. Explain interoperability: describe what clients send and accept, with the evidence for each claim.
3. Review compatible changes: give a proposal a place, a compatibility analysis and a test.

The project claims no succession to the original authors and no authority over deployed clients. A page here binds nobody.

## How to read a page

The reference holds four kinds of text. A page can hold more than one.

| Kind of text | What it tells you | Where |
|---|---|---|
| Historical | What a source said, with its revision | [Source catalogue](sources.md), [wiki catalogue](archive/wiki.md), [root inventory](identifiers/packets.md), [names that describe the file in a hit](identifiers/file-in-hits.md), [names for what a host offers in a hit](identifiers/host-offers-in-hits.md), [programs that the wiki names](identifiers/wiki-software.md), and the historical claims of the [framing page](specifications/framing.md), of the [GWebCache page](specifications/gwebcache.md), of the [word hash page](specifications/word-hash.md), of the [uptime page](identifiers/node-uptime.md), of the page on [names that gtk-gnutella adds to a hit](identifiers/gtk-gnutella-in-hits.md) and of the page on the [size of a file in a hit](identifiers/size-in-hits.md) |
| Descriptive | What a client does, with the evidence | The [framing page](specifications/framing.md): what three clients' writers and readers do with an empty packet, read from their source. The [vendor codes](identifiers/vendors.md): the code that each client defines as its own. The [uptime page](identifiers/node-uptime.md): what the writers cited there put in the uptime that a node reports. The [names that gtk-gnutella adds to a hit](identifiers/gtk-gnutella-in-hits.md): names that its query hit writers add and that the wiki page *QH2* does not list. The [size of a file in a hit](identifiers/size-in-hits.md): where gtk-gnutella's and GnucDNA's writers put it. The [GWebCache page](specifications/gwebcache.md): what seven clients ask a cache for, and what five of them read in the answer. The [word hash page](specifications/word-hash.md): what the functions cited there compute from a word |
| Proposed | A change under review | None yet |
| Adopted | A requirement this project accepted, with its scope and its test | None yet |

Two cautions apply to every page.

- A name in a historical list shows that the wiki listed it. It does not show that a client supports it.
- A description of one client under stated conditions is not a statement about the network.

[Claims and evidence](evidence.md) explains the kinds of evidence that a claim can have.

## Contents

| Path | Holds |
|---|---|
| [`evidence.md`](evidence.md) | How a claim is stated and which kinds of evidence it can have |
| [`sources.md`](sources.md) | The wiki revisions, the draft of 2003, the GWebCache documents and the two wiki exports that the reference reads, with hashes and measured scope |
| [`archive/wiki.md`](archive/wiki.md) | The main-space pages that the two exports of the Gnutella2 wiki hold, with their revisions, links to lists of captures and a measure of their overlap with the draft of 2003. It holds no wiki text |
| [`identifiers/packets.md`](identifiers/packets.md) | The 18 root packet names that the wiki lists |
| [`identifiers/file-in-hits.md`](identifiers/file-in-hits.md) | Names that describe the file itself in a query hit, with the wiki revisions that first list and first describe each |
| [`identifiers/host-offers-in-hits.md`](identifiers/host-offers-in-hits.md) | Names for what the host of the files offers: uploads by hit group, browsing, chat and a profile, with the wiki revisions that first list and first describe each |
| [`identifiers/gtk-gnutella-in-hits.md`](identifiers/gtk-gnutella-in-hits.md) | Names that gtk-gnutella's query hit writers add and that the wiki page *QH2* does not list, with the code that writes each |
| [`identifiers/node-uptime.md`](identifiers/node-uptime.md) | The uptime that a node reports about itself: the wiki revisions that first list and first describe `/LNI/UP`, and what the cited writers put in `/LNI` and in `/QH2` |
| [`identifiers/size-in-hits.md`](identifiers/size-in-hits.md) | Where the size of a file goes in `/QH2/H/DN` and `/QH2/H/SZ`: what the wiki says, and what gtk-gnutella's and GnucDNA's writers put there |
| [`identifiers/vendors.md`](identifiers/vendors.md) | The vendor codes that seven clients define as their own, with the source of each |
| [`identifiers/wiki-software.md`](identifiers/wiki-software.md) | The names of the entries in the table of the wiki page *Gnutella2-powered software*, with the revision that first lists each and, where there is one, the revision from which it is not listed |
| [`specifications/framing.md`](specifications/framing.md) | An empty ping and pong in two forms, what three clients' writers and readers do with them, and one compound packet |
| [`specifications/gwebcache.md`](specifications/gwebcache.md) | How a client finds hubs through a GWebCache: the request, the lines of the answer, and the boundary with the G2 handshake |
| [`specifications/word-hash.md`](specifications/word-hash.md) | The function that turns a word into an index of a query hash table: the steps, the wiki revisions that give it, the clients' functions that compute it, and synthetic vectors |
| [`tests/framing.json`](tests/framing.json) | The five synthetic byte strings of the example, with their decoded trees |
| [`tests/word-hash.json`](tests/word-hash.json) | The synthetic vectors of the word hash page |
| [`tests/run.md`](tests/run.md) | The blank sheet for a client run |
| [`tests/run-1.md`](tests/run-1.md) | Run 1, a direct TCP exchange between Shareaza and gtk-gnutella |
| [`tools/`](tools/check.py) | The local checks |

Directories for implementation profiles, proposals and decisions appear when they have content.

## Checks

The Python checks need Python 3.10 or later and no package. The Markdown check needs Node.js.

```sh
python3 -I tools/check.py
python3 -I tools/check_docs.py
npx --yes markdownlint-cli2@0.25.0
```

`tools/check.py` decodes the five fixtures and compares them with the framing page. It implements the steps of the word hash page, compares its results with the vectors, and checks the wiki revisions and the clients that the page cites against the source catalogue. In the source rows under `specifications/` it checks the client keys and the pinned commits, and it checks the root inventory, the pages of names that the wiki lists in a hit and the page of programs that the wiki names against the source catalogue. In the vendor codes it checks the form of the tables, the client keys, and that a row of the first table cites the pinned commit. On the uptime page, on the gtk-gnutella page and on the page about the size of a file it checks the form of the table of writers and the pinned commits. On the uptime page and on the page about the size of a file it also checks the cited revisions. A reviewer checks the definitions, the writers and the earlier commits against the client's source. The script makes no network connection and says nothing about any client. Pass it the decompressed wiki exports to compare their page titles with the inventory. With the 2023 export it also checks the first revisions on the pages of names that the wiki lists in a hit and on the uptime page. It then checks that no revision of the wiki page *QH2* holds a name that the uptime page or the gtk-gnutella page calls unlisted. For the word hash page it finds the cited revisions, with the multiplier in the section of each. For the programs that the wiki names it checks each name and its revisions against the wiki's table. Without that export it checks only the form and the order of the rows there, and the set of revisions that they cite.

```sh
python3 -I tools/check.py Gnutella2-20101023181035.xml g2.doxu.org-20231122-history.xml
```

`tools/wiki_catalogue.py` rebuilds the table of the wiki catalogue from local copies of its three sources. Continuous integration does not run it, because the sources are not in this repository.

`tools/check_docs.py` checks the links and anchors between the pages. Continuous integration runs the three commands of the first block and builds the site.

## Licences

Pages are under CC BY 4.0, except those in `identifiers/` and `tests/`. Those two directories, registries and fixtures included, are under CC0 1.0. The scripts are under the MIT licence. Historical material keeps its own terms. [`LICENSES/README.md`](LICENSES/README.md) maps each path to its licence.

## Taking part

Read [Contributing](CONTRIBUTING.md) before you open a pull request. Report a weakness in a client or in the protocol privately, as the [security policy](SECURITY.md) describes, and never in an issue.
