# Gnutella2 Protocol Reference

Gnutella2 (G2) is a peer-to-peer protocol for finding and sharing files. This reference describes its packets and exchanges for people who write or maintain a client, and gives the evidence for each claim. Its pages are kept in a [GitHub repository](https://github.com/gnutella2-community/gnutella2-spec), and the [site](https://gnutella2-community.github.io/gnutella2-spec/) shows the same pages.

**Status.** Working draft. It describes all 18 root packets that the wiki lists, from finding a hub to a search and its results, and the download of a file. No page has had an independent technical review. One client run is recorded.

**Where to start.** Read [words and notation](#words-and-notation), then the pages below in their order. The site menu has the same order. To look up a name, go to the page [root packets and names](identifiers/packets.md).

**A first client.** A small first goal is a leaf that searches through one hub and answers searches, over TCP alone. It can then download a file. You need the address of a hub or of a GWebCache. Read these pages:

1. The pages up to [a first search](specifications/first-search.md). You can leave the page about the UDP header for later.
2. In [searching through hubs](specifications/search.md), the sections [The query: /Q2](specifications/search.md#the-query-q2), [The acknowledgement: /QA](specifications/search.md#the-acknowledgement-qa) and [Limits for the searcher](specifications/search.md#limits-for-the-searcher).
3. [Answering a search](specifications/query-hit.md).
4. [Downloading a file](specifications/download.md), to fetch one of the results.

Compression is optional in each direction of a connection. To read the bytes of the examples as they are, do not offer it ([tcp-connection#H6](specifications/tcp-connection.md#what-the-wiki-says)). [Compressing a TCP connection](specifications/compression.md) shows how to add it later.

## The protocol

### Packets on the wire

- [The structure of a packet](specifications/packet-structure.md): the control byte, the length, the name, the children and the payload, and the steps to read them, with six examples.
- [Common data types](specifications/data-types.md): the bytes of an integer, a time, a node address, a GUID and a string.
- [The header of a UDP datagram](specifications/udp-header.md): the eight bytes before a packet that travels over UDP, how a packet is split, and the acknowledgement, with three examples.

### Finding hubs and connecting

- [Finding hubs and keeping connections](specifications/connections.md): where a node gets the addresses of hubs, the first connection, when to ping or to give up, and the packet `/CLOSE`, which says why a connection closes, with an example.
- [Finding hubs through a GWebCache](specifications/gwebcache.md): when to ask a cache, the request, the lines of the answer, and where the G2 handshake begins, with an example.
- [Opening a TCP connection](specifications/tcp-connection.md): the three blocks of headers, how two nodes agree on the protocol, the roles and compression, and what six clients write.
- [Compressing a TCP connection](specifications/compression.md): one compressed stream for each direction, when to flush it, how to read packets from it, and what five clients write, with an example.
- [Being a hub or a leaf](specifications/hub-or-leaf.md): which nodes should be hubs, what a hub has to do, how many connections each role keeps, and how a node changes its role.
- [Keeping neighbours informed](specifications/neighbour-information.md): when to send `/LNI` and `/KHL`, what they carry, and the lists of hubs that a node keeps, with an example of each packet.
- [Advertising a hub](specifications/hub-advertisement.md): the packet `/HAW`, with which the address of a hub walks from one hub to another, with an example.
- [Ping and pong](specifications/framing.md): how a node checks a connection and whether it receives UDP, the bytes of `/PI` and `/PO`, the names inside them, and a recorded run.

### Searching

- [Telling a hub what a node shares](specifications/query-hash-tables.md): the query hash table, the packet `/QHT` that carries it, and how a hub uses it to pass searches on, with an example.
- [The word hash of query hash tables](specifications/word-hash.md): the steps that turn a word or the hash of a file into an index, what clients do with letters outside ASCII, and test vectors.
- [A first search, step by step](specifications/first-search.md): one search over TCP from the question to the result, with the bytes of its five packets.
- [Searching through hubs](specifications/search.md): the steps of a search, three ways to send a query, the query key and the acknowledgement, with an example of each packet.
- [Answering a search](specifications/query-hit.md): how a query hit travels, and every name that the wiki lists inside it: the node that sends the results, what it offers, and the name, the size and the hashes of each file, with examples.
- [Metadata in searches and results](specifications/metadata.md): the XML document with the title, the length and other properties of a file, where it travels, and when a file matches, with an example.
- [Routes to a node or a search](specifications/routing.md): how a hub finds the way for a result and for an addressed packet, where it can forward one, and how long it keeps a route.
- [Asking a hub for other hubs](specifications/hub-list-request.md): the answer `/KHLA` over UDP, and an inferred form of the request `/KHLR`, with an example of each.

### Getting a file

- [Asking a node to connect back](specifications/push.md): the packet `/PUSH`, how it reaches a firewalled node through a hub, and the push handshake.
- [Downloading a file](specifications/download.md): the HTTP request and its answer, the wait in a queue, files that a node has only in part, the headers that name other sources, downloading from several of them at once, and the check of the bytes, with an example.
- [Checking a file with a tree hash](specifications/tree-hash.md): how a TigerTree is built, how two nodes exchange one, and how to find the bad pieces of a file, with an example that has real hashes.

### Other packets

- [Asking for a user profile](specifications/user-profile.md): the packets `/UPROC` and `/UPROD`, and the XML of a profile, with an example.
- [Mapping the network with a crawler](specifications/crawler.md): the request `/CRAWLR`, and the answer `/CRAWLA`, in which a node describes itself and its neighbours, with an example.

### Between two users

- [Browsing the files of a node](specifications/browse-host.md): the HTTP request for the list of the files that a node shares, and the packets of the answer, with an example.
- [Chatting with a user](specifications/chat.md): the three blocks that open a chat, the packets `/CHATREQ`, `/CHATANS` and `/CMSG`, and what two clients write, with an example.

### Names and codes

- [Root packets and names](identifiers/packets.md): an index from the name of a packet or a child to its page, and the root packets that the wiki lists.
- [Names inside a /KHL](identifiers/khl.md): the children of `/KHL` that the wiki lists, with their payloads, what one function each of GnucDNA, Quazaa and Shareaza writes there, and three examples.
- [The uptime of a node](identifiers/node-uptime.md): the payload of `/LNI/UP`, and what the cited writers put there and in `/QH2/UP`.
- [The TLS child](identifiers/tls.md): an empty child of `/LNI`, `/PUSH` and `/QH2` that, in the wiki, says that a node supports TLS connections, and when gtk-gnutella writes it.
- [Vendor codes](identifiers/vendors.md): the four-byte codes that nine clients define as their own.

### Tests

The fixtures hold the bytes of the examples in JSON, with the names and the payloads:

| Page | Fixtures |
|---|---|
| The structure of a packet | [packet-structure.json](tests/packet-structure.json) |
| Common data types | [data-types.json](tests/data-types.json) |
| The header of a UDP datagram | [udp-header.json](tests/udp-header.json) |
| Compressing a TCP connection | [compression.json](tests/compression.json) |
| Keeping neighbours informed | [neighbour-information.json](tests/neighbour-information.json) |
| Finding hubs and keeping connections | [connections.json](tests/connections.json) |
| Advertising a hub | [hub-advertisement.json](tests/hub-advertisement.json) |
| Ping and pong | [framing.json](tests/framing.json) for the empty forms and the compound packet, [ping-pong.json](tests/ping-pong.json) for the names |
| Telling a hub what a node shares | [query-hash-tables.json](tests/query-hash-tables.json) |
| The word hash | [word-hash.json](tests/word-hash.json) |
| A first search | [first-search.json](tests/first-search.json) |
| Searching through hubs | [search.json](tests/search.json) |
| Answering a search | [query-hit.json](tests/query-hit.json), [urn-in-hits.json](tests/urn-in-hits.json) for the hashes |
| Metadata in searches and results | [metadata.json](tests/metadata.json) |
| Asking a node to connect back | [push.json](tests/push.json) |
| Checking a file with a tree hash | [tree-hash.json](tests/tree-hash.json) |
| Asking a hub for other hubs | [hub-list-request.json](tests/hub-list-request.json) |
| Asking for a user profile | [user-profile.json](tests/user-profile.json) |
| Mapping the network with a crawler | [crawler.json](tests/crawler.json) |
| Browsing the files of a node | [browse-host.json](tests/browse-host.json) |
| Chatting with a user | [chat.json](tests/chat.json) |
| Names inside a /KHL | [khl.json](tests/khl.json) |
| The TLS child | [tls.json](tests/tls.json) |

The examples of a first search, a search, a query hit, a push, a download and a query hash table belong together. The first search over TCP and the search over UDP show two ways to send the same query, and the others use the same file and the same nodes.

[Run 1](tests/run-1.md) records a direct TCP exchange between Shareaza and gtk-gnutella. The [blank sheet](tests/run.md) is for another run of that exchange.

## Words and notation

- **Node, neighbour and searcher.** A node is a running client on the network. Two nodes with a TCP connection between them are neighbours. The searcher is the node that starts a search.
- **Hub and leaf.** Two roles that a node can have. In the wiki, a hub is connected to other hubs and to leaves, and a leaf is connected to hubs (source [NODES](sources.md#historical-wiki-pages), revision 1633). In the TCP handshake that the wiki describes, a node declares its role. A hub and its neighbouring hubs form a hub cluster.
- **Packet, child and path.** A packet can contain other packets, called its children. A path names a packet with slashes: in `/QH2/H`, `QH2` is the root packet and `H` is its child.
- **Payload.** The data of a packet, without its children.
- **GUID.** A sequence of 16 bytes that is meant to be unique. It names a node, a search or, in `/HAW`, one packet.
- **Node address.** An IP address and a port.
- **Query hit.** In the wiki, `/QH2` is a query hit, which carries results of a search. Each `/QH2/H` in it describes one result.
- **Firewalled.** A node is firewalled when it cannot receive what other nodes send without being asked: TCP connections, UDP datagrams or both. The word does not always cover both. A page says which one it means where that matters.
- **Gnutella.** An older network with a protocol of its own. An ultrapeer is its counterpart of a hub. Some clients work on both networks.
- **Writer and reader.** A writer is the code of a client that builds a packet. A reader is the code that interprets one.
- **Arrows in a diagram of an exchange.** A solid arrow is something that one participant sends to another. A dashed arrow opens a TCP connection, and points away from the node that opens it. A frame marked *opt* does not always happen, and one marked *alt* shows alternatives.
- **Source key.** In a citation, a word in capitals such as `SHAREAZA` or `FRAME` names an entry of the [source catalogue](sources.md).
- **Claim identifier.** A letter and a number, such as `F2`, name one claim or one table row of a page. On most pages `H` marks what the wiki says, `W` what a client writes, `R` what a client reads and `V` an example. Other pages cite a claim with the name of its page, as in `framing#F2`. On the site, the identifier at the start of a claim or a row is a link to it, and you can copy its address.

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
- [Wiki revisions for the names in query hits](archive/names-in-hits.md): the revisions that first list and describe each name.
- [Programs that the wiki names](archive/wiki-software.md): the names in the wiki's table of clients, with the revision that first lists each and, where there is one, the revision from which it is not listed.

## Checks

The Python checks need Python 3.10 or later and no package. The Markdown check needs Node.js.

```sh
python3 -I tools/check.py
python3 -I tools/check_docs.py
npx --yes markdownlint-cli2@0.25.0
```

The first command compares the fixtures, the registries and the citations with the rest of this repository. The second checks the links and anchors between the pages, the form of the diagrams, that each claim is declared in a form that the site gives an anchor, and that the menu of the site names each page once. The third checks the Markdown style. They make no statement about any client: a reviewer checks each citation of a client against its source. Continuous integration runs the three commands, builds the site, draws its diagrams with [`tools/diagrams/render.mjs`](tools/diagrams/render.mjs), checks it with [`tools/check_site.py`](tools/check_site.py), tests the anchors of claims with [`tools/test_claims.py`](tools/test_claims.py) and the drawing with [`tools/test_diagrams.py`](tools/test_diagrams.py), and publishes the site from `main`.

With local copies of the two wiki exports, [`tools/check.py`](tools/check.py) also compares the names and revisions on some pages with the wiki. The head of the script says what it checks with the exports and without them.

```sh
python3 -I tools/check.py Gnutella2-20101023181035.xml g2.doxu.org-20231122-history.xml
```

The [source catalogue](sources.md#reproducing-the-counts) and the [wiki catalogue](archive/wiki.md#reproducing-the-table) say how to reproduce their figures.

## Licences

Pages are under CC BY 4.0, except those in `identifiers/` and `tests/` and two lists in `archive/`. Those two directories, registries and fixtures included, and the two lists are under CC0 1.0. The scripts and the layout of the site are under the MIT licence. A file can state its own licence. Historical material keeps its own terms. [`LICENSES/README.md`](LICENSES/README.md) maps each path to its licence.
