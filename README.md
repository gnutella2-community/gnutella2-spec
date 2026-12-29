# Gnutella2 Protocol Reference

Gnutella2 (G2) is a peer-to-peer protocol for finding and sharing files. This reference describes its packets and exchanges for people who write or maintain a client, and gives the evidence for each claim. Its pages are kept in a [GitHub repository](https://github.com/gnutella2-community/gnutella2-spec), and the [site](https://gnutella2-community.github.io/gnutella2-spec/) shows the same pages.

**Status.** Working draft. It covers a small part of the protocol. No page has had an independent technical review. One client run is recorded.

New to Gnutella2? Read [words and notation](#words-and-notation), then [the structure of a packet](specifications/packet-structure.md) and [direct TCP ping and pong](specifications/framing.md), which goes from the bytes of two small packets to a recorded run. To write a client, go on with [opening a TCP connection](specifications/tcp-connection.md), [keeping neighbours informed](specifications/neighbour-information.md), [telling a hub what a node shares](specifications/query-hash-tables.md), [the header of a UDP datagram](specifications/udp-header.md), [asking a hub for other hubs](specifications/hub-list-request.md), [searching through hubs](specifications/search.md), [answering a search](specifications/query-hit.md) and [asking a node to connect back](specifications/push.md).

## The protocol

### Packets on the wire

- [The structure of a packet](specifications/packet-structure.md): the control byte, the length, the name, the children and the payload, with four examples.
- [The header of a UDP datagram](specifications/udp-header.md): the eight bytes before a packet that travels over UDP, how a packet is split, and the acknowledgement, with three examples.
- [Direct TCP ping and pong](specifications/framing.md): the bytes of `/PI` and `/PO` with an empty body, what the inspected writers and readers of three clients do with them, and one compound packet.
- [Names inside a ping and a pong](identifiers/ping-pong.md): children of `/PI` and `/PO` that the wiki lists or that GnucDNA writes, with their payloads, and two examples of a ping.
- [Names inside a /KHL](identifiers/khl.md): children of `/KHL` that the wiki lists, with their payloads, what one function of GnucDNA and one of Quazaa write there, and three examples.
- [Root packets](identifiers/packets.md): the names that the wiki lists, and the pages of this reference about some of them.

### Finding hubs and connecting

- [Finding hubs through a GWebCache](specifications/gwebcache.md): the request, the lines of the answer, and where the G2 handshake begins.
- [Asking a hub for other hubs](specifications/hub-list-request.md): the answer `/KHLA` over UDP, and an inferred form of the request `/KHLR`, with an example of each.
- [Opening a TCP connection](specifications/tcp-connection.md): the three blocks of headers, how two nodes agree on the protocol, the roles and compression, and what six clients write.
- [Keeping neighbours informed](specifications/neighbour-information.md): when to send `/LNI` and `/KHL`, what they carry, and the lists of hubs that a node keeps, with an example of each packet.

### Searching

- [Searching through hubs](specifications/search.md): the steps of a search, the query, the query key and the acknowledgement, with an example of each packet.
- [Answering a search](specifications/query-hit.md): how a query hit travels, the node that sends the results, and where a file is, with an example.
- [Asking a node to connect back](specifications/push.md): the packet `/PUSH`, how it reaches a firewalled node through a hub, and the push handshake.
- [Telling a hub what a node shares](specifications/query-hash-tables.md): the query hash table, the packet `/QHT` that carries it, and how a hub uses it to pass searches on, with an example.
- [The word hash of query hash tables](specifications/word-hash.md): the steps that turn a word into an index, with test vectors.
- [The file in a query hit](identifiers/file-in-hits.md): names inside `/QH2/H` such as `DN`, `SZ` and `URN`, where the size of the file goes, and the hash in `/QH2/H/URN`.
- [What a host offers in a query hit](identifiers/host-offers-in-hits.md): uploads by hit group, browsing, chat and a profile.
- [Names that gtk-gnutella adds to a query hit](identifiers/gtk-gnutella-in-hits.md): names that its query hit writers add and that the wiki page *QH2* does not list, with the payload of each.

### Information about a node

- [The uptime of a node](identifiers/node-uptime.md): the payload of `/LNI/UP`, and what the cited writers put there and in `/QH2/UP`.
- [The TLS child](identifiers/tls.md): an empty child of `/LNI`, `/PUSH` and `/QH2` that, in the wiki, says that a node supports TLS connections, and when gtk-gnutella writes it.
- [Vendor codes](identifiers/vendors.md): the four-byte codes that nine clients define as their own.

### Tests

- Fixtures: the [four examples](tests/packet-structure.json) of the structure of a packet, the [three examples](tests/udp-header.json) of the header of a UDP datagram, the [four examples](tests/search.json) of the packets of a search, the [two examples](tests/hub-list-request.json) of a request for hubs and its answer, the examples of [a query hit](tests/query-hit.json) and of [a push](tests/push.json), the [two examples](tests/query-hash-tables.json) of a query hash table, the [two examples](tests/neighbour-information.json) of `/LNI` and `/KHL`, the [five byte strings](tests/framing.json) of the ping and pong page, the [two examples](tests/ping-pong.json) of names inside a ping, the [three examples](tests/khl.json) of names inside a `/KHL`, the [example](tests/tls.json) of the TLS child, the [two examples](tests/urn-in-hits.json) of `/QH2/H/URN`, and the [vectors](tests/word-hash.json) of the word hash page.
- [Run 1](tests/run-1.md): a direct TCP exchange between Shareaza and gtk-gnutella. The [blank sheet](tests/run.md) is for another run of that exchange.

## Words and notation

- **Packet, child and path.** A packet can contain other packets, called its children. A path names a packet with slashes: in `/QH2/H`, `QH2` is the root packet and `H` is its child.
- **Query hit.** In the wiki, `/QH2` is a query hit, which carries results of a search. Each `/QH2/H` in it describes one result.
- **Hub and leaf.** Two roles that a node can have. In the wiki, a hub is connected to other hubs and to leaves, and a leaf is connected to hubs (source [NODES](sources.md#historical-wiki-pages), revision 1633). In the TCP handshake that the wiki describes, a node declares its role.
- **Writer and reader.** A writer is the code of a client that builds a packet. A reader is the code that interprets one.
- **Source key.** In a citation, a word in capitals such as `SHAREAZA` or `FRAME` names an entry of the [source catalogue](sources.md).
- **Claim identifier.** A letter and a number, such as `F2`, name one claim or one table row of a page. Other pages cite it with the name of its page, as in `framing#F2`. On the site, the identifier at the start of a claim or a row is a link to it, and you can copy its address.

## How to read a page

A page about the protocol gives the bytes, the fields, the names or the steps first. What the clients do comes next. The history of the sources comes last. The reference has four kinds of text, and a page can hold more than one.

| Kind of text | What it tells you |
|---|---|
| Descriptive | What a client does, with the evidence |
| Historical | What a source said, with its revision |
| Proposed | A change under review. There is none yet |
| Adopted | A requirement this project accepted, with its scope and its test. There is none yet |

Two cautions apply to every page.

- A name that comes from the wiki shows that the wiki listed it. It does not show that a client supports it.
- A description of one client under stated conditions is not a statement about the network.

[Claims and evidence](evidence.md) explains the kinds of evidence that a claim can have.

## About this project

This project has three jobs, and each can progress without the others.

1. Explain interoperability: describe what clients send and accept, with the evidence for each claim.
2. Review compatible changes: give a proposal a place, a compatibility analysis and a test.
3. Preserve the sources: say which historical texts exist, where, and in which revision.

The project claims no succession to the original authors and no authority over deployed clients. A page here binds nobody.

## Taking part

Read [Contributing](CONTRIBUTING.md) before you open a pull request. Report a weakness in a client or in the protocol privately, as the [security policy](SECURITY.md) describes, and never in an issue.

## Sources and history

The Gnutella2 standard was maintained on a wiki. The last edit in the known exports of that wiki dates from 2022, and its original hosts may not answer. These pages record where the claims come from. You do not need them to read the rest.

- [Source catalogue](sources.md): the client repositories, the documents, the wiki revisions and the two wiki exports that the reference cites, with commits and hashes.
- [Wiki catalogue](archive/wiki.md): the main-space pages that the two wiki exports hold, with their revisions and links to lists of captures. It holds no wiki text.
- [Wiki revisions for some names in query hits](archive/names-in-hits.md): the revisions behind two of the pages on query hits.
- [Programs that the wiki names](archive/wiki-software.md): the names in the wiki's table of clients, with the revision that first lists each and, where there is one, the revision from which it is not listed.

## Checks

The Python checks need Python 3.10 or later and no package. The Markdown check needs Node.js.

```sh
python3 -I tools/check.py
python3 -I tools/check_docs.py
npx --yes markdownlint-cli2@0.25.0
```

The first command compares the fixtures, the registries and the citations with the rest of this repository. The second checks the links and anchors between the pages, that each claim is declared in a form that the site gives an anchor, and that the menu of the site names each page once. The third checks the Markdown style. They make no statement about any client: a reviewer checks each citation of a client against its source. Continuous integration runs the three commands, builds the site, checks it with [`tools/check_site.py`](tools/check_site.py), tests the anchors of claims with [`tools/test_claims.py`](tools/test_claims.py) and publishes the site from `main`.

With local copies of the two wiki exports, [`tools/check.py`](tools/check.py) also compares the names and revisions on some pages with the wiki. The head of the script says what it checks with the exports and without them.

```sh
python3 -I tools/check.py Gnutella2-20101023181035.xml g2.doxu.org-20231122-history.xml
```

The [source catalogue](sources.md#reproducing-the-counts) and the [wiki catalogue](archive/wiki.md#reproducing-the-table) say how to reproduce their figures.

## Licences

Pages are under CC BY 4.0, except those in `identifiers/` and `tests/` and two lists in `archive/`. Those two directories, registries and fixtures included, and the two lists are under CC0 1.0. The scripts and the layout of the site are under the MIT licence. A file can state its own licence. Historical material keeps its own terms. [`LICENSES/README.md`](LICENSES/README.md) maps each path to its licence.
