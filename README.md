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

## Where to start

- **New to Gnutella2.** Read the next section, then [direct TCP ping and pong](specifications/framing.md), which follows two small packets from the wiki to a recorded run.
- **Looking up a packet, a name or a behaviour.** Use the [contents](#contents), or start from the packet's name in the [root inventory](identifiers/packets.md).
- **Adding or correcting a claim.** Read [claims and evidence](evidence.md), then [Contributing](CONTRIBUTING.md).

## Words and notation

- **Packet, child and path.** A packet can contain other packets, called its children. A path names a packet with slashes: in `/QH2/H`, `QH2` is the root packet and `H` is its child.
- **Query hit.** In the wiki, `/QH2` is a query hit, which carries results of a search. Each `/QH2/H` in it describes one result.
- **Hub and leaf.** Two roles that a node can have. In the TCP handshake that the wiki describes, a node declares its role.
- **Writer and reader.** A writer is the code of a client that builds a packet. A reader is the code that interprets one.
- **Source key.** In a citation, a word in capitals such as `SHAREAZA` or `FRAME` names an entry of the [source catalogue](sources.md).
- **Claim identifier.** A letter and a number, such as `F2`, name one claim or one table row of a page. Other pages cite it with the name of its page, as in `framing#F2`.

## How to read a page

The reference has four kinds of text. A page can hold more than one: the [framing page](specifications/framing.md) says what the wiki describes and also what three clients' code does.

| Kind of text | What it tells you |
|---|---|
| Historical | What a source said, with its revision |
| Descriptive | What a client does, with the evidence |
| Proposed | A change under review. There is none yet |
| Adopted | A requirement this project accepted, with its scope and its test. There is none yet |

Two cautions apply to every page.

- A name in a historical list shows that the wiki listed it. It does not show that a client supports it.
- A description of one client under stated conditions is not a statement about the network.

[Claims and evidence](evidence.md) explains the kinds of evidence that a claim can have.

## Contents

### Packet names and client codes

- [Root inventory](identifiers/packets.md): the 18 root packet names that the wiki lists, with links to the pages about some of them.
- [Vendor codes](identifiers/vendors.md): the four-byte codes that seven clients define as their own, with the source of each.
- [Programs that the wiki names](identifiers/wiki-software.md): the names in the wiki's table of clients, with the revision that first lists each and, where there is one, the revision from which it is not listed.

### Query hits, `/QH2`

- [Names that describe the file](identifiers/file-in-hits.md): names inside `/QH2/H` that describe the file itself, such as `DN`, `SZ` and `URN`.
- [Names for what the host offers](identifiers/host-offers-in-hits.md): uploads by hit group, browsing, chat and a profile.
- [The size of a file](identifiers/size-in-hits.md): where the wiki puts it in `/QH2/H/DN` and `/QH2/H/SZ`, and what gtk-gnutella's and GnucDNA's writers put there.
- [Names that gtk-gnutella adds](identifiers/gtk-gnutella-in-hits.md): names that its query hit writers add and that the wiki page *QH2* does not list, with the code that writes each.

### Node information, `/LNI`

- [The uptime that a node reports](identifiers/node-uptime.md): `/LNI/UP` in the wiki, and what the cited writers put in `/LNI/UP` and in `/QH2/UP`.
- The [vendor codes](identifiers/vendors.md) page also names the function of each client that writes `/LNI/V`.

### Exchanges and functions

- [Direct TCP ping and pong](specifications/framing.md): `/PI` and `/PO` with an empty body in two forms, what three clients' writers and readers do with them, and one compound packet.
- [Finding hubs through a GWebCache](specifications/gwebcache.md): the request, the lines of the answer, and where the G2 handshake begins.
- [The word hash of query hash tables](specifications/word-hash.md): the steps that turn a word into an index, the functions that compute it, and synthetic vectors.

### Tests

- Fixtures: the [five byte strings](tests/framing.json) of the framing page and the [vectors](tests/word-hash.json) of the word hash page.
- [Run 1](tests/run-1.md): a direct TCP exchange between Shareaza and gtk-gnutella. The [blank sheet](tests/run.md) is for another run of that exchange.

### Sources and evidence

- [Claims and evidence](evidence.md): how a claim is stated and which kinds of evidence it can have.
- [Source catalogue](sources.md): the wiki revisions, the other documents, the two wiki exports and the client repositories that the reference cites, with hashes and commits.
- [Wiki catalogue](archive/wiki.md): the main-space pages that the two wiki exports hold, with their revisions and links to lists of captures. It holds no wiki text.

Directories for implementation profiles, proposals and decisions appear when they have content.

## Checks

The Python checks need Python 3.10 or later and no package. The Markdown check needs Node.js.

```sh
python3 -I tools/check.py
python3 -I tools/check_docs.py
npx --yes markdownlint-cli2@0.25.0
```

The first command compares the fixtures, the registries and the citations with the rest of this repository. The second checks the links and anchors between the pages, and the third the Markdown style. They make no statement about any client: a reviewer checks each citation of a client against its source. Continuous integration runs the three commands and builds the site.

With local copies of the two wiki exports, [`tools/check.py`](tools/check.py) also compares the names and revisions on some pages with the wiki. The head of the script says what it checks with the exports and without them.

```sh
python3 -I tools/check.py Gnutella2-20101023181035.xml g2.doxu.org-20231122-history.xml
```

The [source catalogue](sources.md#reproducing-the-counts) and the [wiki catalogue](archive/wiki.md#reproducing-the-table) say how to reproduce their figures.

## Licences

Pages are under CC BY 4.0, except those in `identifiers/` and `tests/`. Those two directories, registries and fixtures included, are under CC0 1.0. The scripts are under the MIT licence. A file can state its own licence. Historical material keeps its own terms. [`LICENSES/README.md`](LICENSES/README.md) maps each path to its licence.

## Taking part

Read [Contributing](CONTRIBUTING.md) before you open a pull request. Report a weakness in a client or in the protocol privately, as the [security policy](SECURITY.md) describes, and never in an issue.
