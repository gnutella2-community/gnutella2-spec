# Searching through hubs

A node searches Gnutella2 by sending its query to one hub after another. This page covers the steps of a search and the four packets that carry it: the query `/Q2`, the request for a query key `/QKR`, the answer `/QKA` and the acknowledgement `/QA`. The results come back in query hits, `/QH2`, which have [a page of their own](query-hit.md). [A first search, step by step](first-search.md) shows a whole exchange. The steps and the formats come from the wiki (H1 to H14). Five inspected clients write some of these packets (W1 to W11). R1 to R6 say what three clients read in `/QKA` and `/QA`.

**Status.** Working description. The byte examples are synthetic. The source claims come from reading six clients at pinned commits on 29 and 30 December 2026. No run is recorded.

## The steps of a search

The node that searches is the searcher. It gives the search an identifier, a GUID, and uses the same one with each hub (H3, H10). It keeps a list of the hubs that it knows, the query keys that it has received, and the hubs that this search has covered. It repeats these steps with one hub after another (H1):

1. **Choose a hub.** It takes a hub that was seen recently, that this search has not covered, and that it is allowed to contact again.
2. **Get a query key.** If it has no key for this hub, it sends `/QKR` over UDP. The hub answers with `/QKA`, and the searcher keeps the key for later queries (H11). A query key is a number of 32 bits that a hub issues for one return address, and sends to that address. The wiki's aim is that a node cannot get a key for an address that it does not control (H2).
3. **Send the query.** It sends `/Q2` over UDP, with its return address and the key.
4. **Read the acknowledgement.** The hub checks the key and answers with `/QA`. The searcher marks the hubs in `D` as covered, adds the hubs in `S` to the hubs that it knows, and waits as long as `RA` says before it contacts this hub again (H1, H10, H12).
5. **Collect the results.** The hub searches its own files and passes the query on to the neighbours that may have a match. Nodes with a match send their results to the return address, or through their hub. Results can arrive while the searcher goes on.
6. **Decide whether to go on.** The searcher skips the hubs that are covered and continues with others.

These steps describe a searcher that receives UDP. The next section gives the other ways.

## Three ways to send a query

| | Over TCP | Over UDP | Over UDP, with the help of a hub |
|---|---|---|---|
| Who uses it | A leaf, with a hub that it is connected to | A node that can receive UDP, with any hub | A leaf that can send UDP and cannot receive it, with any hub |
| The query key | None | The searcher sends the other hub `/QKR` with `RNA` | The leaf sends its own hub `/QKR` over TCP, with `RNA` and `QNA` |
| `/Q2/UDP` | Not needed | The address of the searcher and the key | The address of its own hub and the key |
| `/QA` | Over the connection | To the searcher | To its own hub, which passes it on with `FR` |
| The results | Over the connection | To the searcher | To its own hub, which passes them on |
| Claims | H3, H4 | H1, H2, H4, H9 | H2, H4, H9, H12, [query-hit#H1](query-hit.md#what-the-wiki-says) |

Over TCP, the leaf needs neither a key nor a return address: `/Q2/UDP`, which holds both, is optional there (H4). Start with this way: [a first search, step by step](first-search.md) gives the bytes of each packet. The hub acknowledges this query too (H3). [The request for a key](#the-request-for-a-key-qkr) gives the details of the third way.

## Passing a query on

| The query came | The hub sends it to |
|---|---|
| Over UDP, or from a leaf | Its leaves and its neighbouring hubs |
| From another hub over TCP | Its leaves only |

A neighbour can give the hub a query hash table, which shows the words that it may have a match for. [Telling a hub what a node shares](query-hash-tables.md) covers these tables. When the hub has a table for a connection, it uses the table to decide whether to send the query there. Three inspected clients do not pass the search of another node to a leaf that has given no table ([query-hash-tables#R1 to R3](query-hash-tables.md#how-the-inspected-clients-use-a-table)). The hub drops a query that it has already received (H1, H5). A hub that receives the query from another hub over TCP sends no acknowledgement (H1, H10).

## Common payloads

[Common data types](data-types.md) gives the forms of a node address, a GUID, a string and an integer (H14).

## The query: /Q2

The payload is the GUID of the search (H3). The wiki lists these children:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /Q2/UDP | Where the replies go | A node address, then the query key of 32 bits | H4 |
| /Q2/URN | The exact file that is sought | The name of the kind of URN, then the URN. For a hash, the forms are those of [the hash in a hit](query-hit.md#the-hashes-of-a-file) | H6 |
| /Q2/DN | The words that are sought | Text in the [query language](#the-query-language) | H6 |
| /Q2/MD | Properties that are sought, such as a title | [An XML document](metadata.md) that names its metadata schema | H6 |
| /Q2/SZR | The smallest and the largest size, in bytes | Two integers, both of 32 bits or both of 64 | H6 |
| /Q2/NAT | The searcher is firewalled: it cannot receive incoming connections or datagrams | None | H7 |
| /Q2/I | The kinds of information that are wanted | A list of strings, such as `URL`, `DN` and `MD` | H7 |

- `UDP` is required when the query travels over UDP (H4).
- A query can have several `URN` children. A file matches when one of them matches. When a query has a `URN`, only its URNs count, even if the receiver does not know their kind (H6).
- A firewalled node should not answer a query that has `NAT`, because neither side could connect to the other (H7).
- With `I`, a node returns only the kinds of information that are named. Without it, a node returns all that it reasonably can. It gives the usual URNs in both cases (H7).

### The query language

A search text is a list of words, and a word is a sequence of letters and digits (H8):

| Text | What matches |
|---|---|
| `river song` | Both words, in any order |
| `river -song` | The first word without the second |
| `"river song"` | Both words, in this order |
| `lake -"river song"` | The word `lake`, without the two others in this order |

A text that is sent to other nodes must have at least one word that is not excluded (H8). In the wiki, a word made of digits alone does not go in a query hash table, so it does not help a hub to choose where to send the query ([query-hash-tables#H3](query-hash-tables.md#what-the-wiki-says)).

## The request for a key: /QKR

The packet has no payload of its own. The wiki lists these children (H9):

| Path | What it says | Payload |
|---|---|---|
| /QKR/RNA | The address for which the key is requested. The answer goes there | A node address |
| /QKR/QNA | A leaf asks its own hub, over TCP, for a key of the hub at this address | A node address |
| /QKR/SNA | The leaf for which a hub sends this request | The address of the leaf |
| /QKR/REF | The hub should ask for a new key and not use a stored one | None |

`RNA` is required. A leaf that cannot receive UDP uses a hub that it is connected to. It sends that hub a `/QKR` with `QNA`, which holds the address of the other hub. The connected hub returns a stored key, or sends the other hub a request with the leaf's address in `SNA`. The other hub issues the key for the hub that asks, and repeats `SNA` in its answer, so that the connected hub knows which leaf the key is for (H9). The key is for the address of the connected hub, so the leaf puts that address and the key in `/Q2/UDP` (H2, H4, H9).

## The answer with a key: /QKA

The packet has no payload of its own. The wiki lists these children (H11):

| Path | What it says | Payload |
|---|---|---|
| /QKA/QK | The query key. Without this child, the hub does not allow queries | 32 bits |
| /QKA/SNA | The address for which the key was issued. When the request had an `SNA`, the same address as there | A node address. The port is optional |
| /QKA/QNA | The hub that issued the key, when another hub passes the answer on to a leaf | A node address. The port is optional |
| /QKA/CACHED | The key was stored at the hub that sends this answer | None |

`SNA` is required. A hub can also send `/QKA` when a query arrives without a valid key. It then does not perform the query (H11).

The two wiki pages describe `SNA` differently when a hub asks for a leaf. The page *QKA* defines it as the address for which the key was issued, which would be the address of the hub. The page *QKR* says that the answer repeats the `SNA` of the request, which is the address of the leaf (H9, H11).

## The acknowledgement: /QA

The payload is the GUID of the query (H10). The wiki lists these children (H12):

| Path | What it says | Payload |
|---|---|---|
| /QA/TS | The time at the sender | A UNIX time of 32 bits |
| /QA/D | A hub that this query has covered | A node address, then the number of its leaves in 16 bits |
| /QA/S | Another hub that the searcher can try | A node address. A time of 32 bits can follow, which says when the hub was last seen |
| /QA/RA | How long the searcher must wait before it contacts this hub again | A number of seconds, in 16 or 32 bits |
| /QA/FR | The hub that sent the acknowledgement, when another hub passes it on to a leaf | A node address. The port is optional |

A hub that performs the query names itself and each neighbouring hub in a `D`, even if it did not pass the query to that neighbour: the hash table already showed that it has no match. A hub that is too busy can send `RA` without performing the query (H12). A hub sends the acknowledgement as soon as it can, because a searcher that waits too long turns to other hubs (H1).

For the address of the hub that sent the acknowledgement, Shareaza, Quazaa and GnucDNA write `FR`, as in the wiki (W8, W9, W11), and Sharelin reads that name (R6). GnucDNA's reader has the name `FA` instead (R4).

This packet acknowledges a query. The acknowledgement in [the header of a UDP datagram](udp-header.md) is a different one: it says that a datagram has arrived.

## Limits for the searcher

The wiki asks a node to send at most eight queries per second for all its searches together, to pause a search after 2400 queries, and to stop sending queries after about 100 valid results (H13).

## Examples

The bytes are synthetic: they are not the output of a client. The searcher is at 192.0.2.1, the hub at 198.51.100.2 and another hub at 203.0.113.3, all with port 6346. The addresses are reserved for documentation. The GUID, the key and the number of leaves, 42, are invented. The query in V3 seeks the word `example`. The time is 2026-01-01 00:00:00 UTC. The integers are little-endian, so the key `A1 B2 C3 D4` is the number 0xD4C3B2A1. V3 repeats the address and the key, and V4 the GUID. [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte before the payload.

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The searcher asks for a key | `/QKR` | `54 0B 51 4B 52 50 06 52 4E 41 C0 00 02 01 CA 18` |
| V2 | The hub answers with a key | `/QKA` | `54 13 51 4B 41 48 04 51 4B A1 B2 C3 D4 50 06 53 4E 41 C0 00 02 01 CA 18` |
| V3 | The searcher sends the query | `/Q2` | `4C 2B 51 32 50 0A 55 44 50 C0 00 02 01 CA 18 A1 B2 C3 D4 48 07 44 4E 65 78 61 6D 70 6C 65 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V4 | The hub acknowledges it | `/QA` | `4C 2D 51 41 48 04 54 53 00 B9 55 69 40 08 44 C6 33 64 02 CA 18 2A 00 40 06 53 CB 00 71 03 CA 18 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V5 | In another search, over TCP, the searcher seeks a file by its SHA-1 | `/Q2` | `4C 2F 51 32 50 19 55 52 4E 73 68 61 31 00 40 41 42 43 44 45 46 47 48 49 4A 4B 4C 4D 4E 4F 50 51 52 53 00 20 21 22 23 24 25 26 27 28 29 2A 2B 2C 2D 2E 2F` |

The child `URN` of V5 holds the string `sha1`, a zero byte and the 20 bytes of the hash. The GUID, `20` to `2F`, is new, because this is another search (H3). The hash is that of the file in [the example of a query hit](query-hit.md#example). The string of this hash is in [the example of a query hash table](query-hash-tables.md#examples), so a hub that has this table sends the search to its node (H6, [query-hash-tables#H10](query-hash-tables.md#what-the-wiki-says)).

Over UDP, each packet follows [the header of a datagram](udp-header.md). The [fixtures](../tests/search.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | gtk-gnutella writes `/QKR` with `RNA`, which holds its own address and port. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qkr`, `g2_build_add_listening_address`, `g2_build_add_host`. Writing. |
| W2 | GnucDNA writes `/QKR` with `RNA`. It holds the client's own address, or the address of a connected hub when the client cannot receive all UDP traffic. An empty child named `dna` follows. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QKR`; `G2Control.cpp`, `CG2Control::Send_QKR`. Writing. |
| W3 | Quazaa writes `/QKR` with `RNA`, which holds its own address. When it is firewalled, it chooses a connected hub. If that hub supports stored keys, Quazaa sends it `QNA`, with `REF` to replace an expired key. Otherwise it sends the request to the queried hub, with the address of the connected hub in `RNA`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/managedsearch.cpp`, `CManagedSearch::searchG2`. Writing. |
| W4 | GnucDNA writes `/QKA` with `QK`, and with `SNA` and `QNA` when it has a value for them. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QKA`. Writing. |
| W5 | Quazaa answers a `/QKR` over UDP with `QK` and `SNA`. It answers a leaf that asks over TCP with `QNA`, `QK` and `CACHED`, without `SNA`, when it has a stored key that is still valid. Otherwise it sends the queried hub a `/QKR` with `SNA` and `RNA`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/datagrams.cpp`, `CDatagrams::onQKR`; `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::onQKR`. Writing. |
| W6 | GnucDNA writes the GUID of `/Q2` and, when it has a value for them, `UDP`, `DN`, `MD`, `SZR` with two integers of 64 bits, and `NAT`, among others. When it sends its own query over TCP, it leaves `UDP` out. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_Q2`; `G2Control.cpp`, `CG2Control::Send_Q2`. Writing. |
| W7 | Quazaa writes the GUID of `/Q2` and, when it has a value for them, `UDP`, `DN` and `MD`, among others. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/query.cpp`, `CQuery::toG2Packet`. Writing. |
| W8 | Shareaza writes `/QA` with `TS`, `FR` and `RA`. `FR` holds an IPv4 address without a port. When the query was performed, a `D` for itself follows. It can add a `D` for other connected hubs, and `S` with or without a time. | Source. SHAREAZA, commit `82d9562582bbec055311691d4fa8d960382b7e49`, `shareaza/NeighboursWithG2.cpp`, `CNeighboursWithG2::CreateQueryWeb`; `shareaza/HubHorizon.cpp`, `CHubHorizonPool::AddHorizonHubs`. Writing. |
| W9 | Quazaa writes `/QA` with `TS`, `FR`, `RA` and `V`, which holds its [vendor code](../identifiers/vendors.md). When the query was performed, a `D` for itself follows. It can add a `D` for other connected hubs, and `S` without a time. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::createQueryAck`; `Quazaa/NetworkCore/hubhorizon.cpp`, `CHubHorizonPool::addHorizonHubs`. Writing. |
| W10 | g2cd writes `/QA` with `TS`, a `D` for itself, and `S` with a time for hubs from its cache. It can add a `D` for connected hubs. The times have the size of `time_t` in the build, where the wiki gives 32 bits (H12). | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Packet.c`, `g2_packet_search_finalize`, `g2_packet_hub_qht_done`, `fill_d_packet`, `write_nats_to_packet`. Writing. |
| W11 | GnucDNA writes the GUID of `/QA` and, when it has a value for them, `TS`, `D`, `S` without a time, `RA` with 32 bits, and `FR` with an IPv4 address and a port. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QA`. Writing. |

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent such a packet or that the network carries it.

## What three clients read in /QKA and /QA

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | GnucDNA reads `QK`, `SNA` and `QNA` from `/QKA`. It takes the first four bytes of `QK` as the key. In `SNA` and `QNA` it reads an IPv4 address, and the port when there is one. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Decode_QKA`. Reading. |
| R2 | gtk-gnutella reads the payload of `QK` from `/QKA` as raw bytes. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/guess.c`, `guess_extract_g2_qk`. Reading. |
| R3 | Sharelin reads `QK` from `/QKA` as an integer of 32 bits. It reads an IPv4 address from `SNA`, and one from `QNA` with the port when there is one. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/search/keygather.cpp`, `KeyGather::onQKA`. Reading. |
| R4 | GnucDNA reads the GUID, `TS`, `D`, `S`, `RA` and `FA` from `/QA`. It reads a `D` of eight bytes, an `S` with or without a time, and an `RA` of 16 or 32 bits. In `FA` it reads an IPv4 address, and the port when there is one. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Decode_QA`. Reading. |
| R5 | gtk-gnutella reads the GUID, `D`, `S` and `RA` from `/QA`, and `TS` when there is an `RA` that is not zero. It reads a `D` of eight bytes, and an `RA` of 16 or 32 bits. It takes the address and the port from an `S` of six bytes, or of ten when a time follows. It reads `TS` as an integer of variable length. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/guess.c`, `guess_g2_rpc_handle`, `guess_handle_qa`, `guess_extract_g2_ts`. Reading. |
| R6 | Sharelin reads the GUID, `D`, `S` and `FR` from `/QA`. It takes an IPv4 address from `D` and from `FR`, and an IPv4 address and a port from `S`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/search/search.cpp`, `Search::onQA`. Reading. |

Each row says which names and forms the cited code reads at the cited commit. It does not say that a release did so.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A search contacts known hubs one after another, and each query covers a hub and its neighbouring hubs. The searcher takes a hub with a recent time that it has not queried in this search and that allows a new contact. The acknowledgement lists the hubs now covered and others to try. The searcher does not query the covered hubs again in this search. The hub also searches its own files, and nodes with a match send results to the searcher, directly or through their hub. A hub drops a query that it has received before. A hub that receives the query from another hub sends no acknowledgement. Hubs should acknowledge as quickly as possible, because a searcher that waits too long turns to other hubs. | History. SEARCH, revision 85147, sections *Model*, *Search Process Walkthrough* and *Performance Considerations*. |
| H2 | A query key belongs to the hub that made it and to one return address, and expires after a relatively long time. The hub sends it to that address. A hub performs a query from a foreign node only if the key matches the return address. The aim is that a node cannot get a key for an address that it does not control. | History. SEARCHKEY, revision 1650, section *Introduction*. |
| H3 | The payload of `/Q2` is a GUID that identifies the search. A hub acknowledges a query that did not come from a hub. | History. Q2, revision 85149, sections *Receiving* and *Payload*. |
| H4 | `/Q2/UDP` holds the return address and a query key of 32 bits. It is required over UDP and optional over TCP. Without it, replies return over TCP. | History. Q2, revision 85149, section */Q2/UDP*. |
| H5 | A query from a leaf or over UDP goes to all connected nodes, and a query from a hub goes to connected leaves only. If there is a query hash table for a link, it filters what is sent on it. | History. Q2, revision 85149, sections *Sending* and *Forwarding*. |
| H6 | `/Q2/URN` can occur more than once, and one match is enough. If a query has one, matching uses URNs alone, whether or not they are understood. `/Q2/DN` holds a text in the simple query language. `/Q2/MD` holds XML in a metadata schema. `/Q2/SZR` holds a minimum and a maximum size in bytes. | History. Q2, revision 85149, sections */Q2/URN*, */Q2/DN*, */Q2/MD* and */Q2/SZR*. |
| H7 | `/Q2/NAT` has no payload and says that the searcher cannot receive incoming traffic. A firewalled node should not reply to it. `/Q2/I` holds an array of strings: `URL`, `DN`, `MD`, `COM`, `PFS` and `A`. With it, a node returns only what is named, and without it, what is feasible. Default URNs are always given. | History. Q2, revision 85149, sections */Q2/NAT* and */Q2/I*. |
| H8 | The query language has words, excluded words with a dash, and sequences in quotes. A dash before a quoted group excludes the group. An external search needs at least one positive word. | History. LANGUAGE, revision 1660, sections *Introduction* and *Examples*. |
| H9 | `/QKR` asks a hub for a query key over UDP. The answer goes to the address in the request. `RNA` is required. A leaf that cannot receive UDP asks for a key for the address of a connected hub. `QNA` goes from a leaf to its hub over TCP. The hub sends `SNA` to another hub on behalf of the leaf. The other hub issues a key for the hub that asks, and its answer holds the same `SNA`. `REF` asks for a key that is not from the store. The page says that `REF` does not appear to be in wide use. | History. QKR, revision 2903, sections *Sending*, *Receiving* and those of the children. |
| H10 | The payload of `/QA` is the GUID of the query. Only a hub sends it, after it has checked the key, and not for a query that came from a hub over TCP. | History. QA, revision 85135, sections *Sending* and *Payload*. |
| H11 | `/QKA` answers a request, or a query with a missing or wrong key, which is then not performed. `QK` has 32 bits, and an answer without it refuses. `SNA` is required and holds the address for which the key was issued. The port is optional in `SNA` and `QNA`. The receiver stores the key for later use. A hub adds `QNA` when it passes an answer on to a leaf. `CACHED` marks a key from the store. | History. QKA, revision 85137, sections *Sending*, *Receiving* and those of the children. |
| H12 | `TS` holds a UNIX time of 32 bits. `D` holds a node address and a leaf count of 16 bits. The sender adds one for itself and each neighbouring hub, whether or not it passed the query on. `S` holds a node address and an optional time of 32 bits, which is omitted for hubs near the sender. The searcher adds these hubs to those that it knows. `RA` holds a delay in seconds, in 16 or 32 bits, and can be sent with or without performing the search. `FR` holds the address of the hub that sent the acknowledgement, when another hub passes it on to a leaf. Its port is optional. | History. QA, revision 85135, sections */QA/TS*, */QA/D*, */QA/S*, */QA/RA* and */QA/FR*. |
| H13 | A client should send at most eight queries per second for all its searches together, pause a search after 2400 queries, and send no more after about 100 valid results. | History. SEARCHDESC, revision 2475, section *Query Throttle*. |
| H14 | Integers have the byte order of the topmost packet, and little-endian is the default. An IPv4 node address has four bytes for the address and two for the port, and the byte order affects only the port. A GUID has 16 bytes. A string is in UTF-8 and ends with a zero byte, which is not required at the end of the payload. | History. DATATYPES, revision 85128, sections *Multi-Byte Integers*, *Network/Node Addresses*, *GUIDs* and *Strings*. |

## Related pages

[A first search, step by step](first-search.md) gives a query, its acknowledgement and its result over TCP. [Answering a search](query-hit.md) covers the query hit, `/QH2`, which carries the results. [Metadata in searches and results](metadata.md) covers `/Q2/MD` and how a file matches it. [Finding hubs and keeping connections](connections.md) says where a node can get the addresses of candidate hubs. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
