# Mapping the network with a crawler

A crawler is a program that explores the network, for example to count its nodes. It asks a node with `/CRAWLR`, and the node describes itself and its neighbours with `/CRAWLA` (H1, H3, H4). With the addresses in the answer, the crawler can go on to other nodes.

A node does not need these packets to connect, to search or to share files.

**Status.** Working description. The byte examples are synthetic. The source claims come from reading four clients on 30 December 2026, each at a pinned commit. No run is recorded.

## The request: /CRAWLR

The packet has no payload. Each of its children asks for one kind of information (H1, H2):

| Path | What it asks for | Payload | Claims |
|---|---|---|---|
| /CRAWLR/RLEAF | The leaves | None in what Shareaza writes | H2, W1 |
| /CRAWLR/RNAME | The nickname | None in what Shareaza writes | H2, W1 |
| /CRAWLR/RGPS | The location, as GPS data | None in what Shareaza writes | H2, W1 |
| /CRAWLR/REXT | Information about the version | Not described | H2 |

The wiki page about `/CRAWLR` does not say how the request travels. Shareaza sends it over UDP (W1), where a packet follows [the header of a datagram](udp-header.md).

## The answer: /CRAWLA

The packet has no payload of its own (H3). It has one child for each node that it describes (H4):

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /CRAWLA/SELF | The node that answers | None described | H4 |
| /CRAWLA/SELF/HUB | The node is a hub | None described | H4 |
| /CRAWLA/SELF/LEAF | The node is a leaf | None described | H4 |
| /CRAWLA/NH | A neighbouring hub | None described | H4 |
| /CRAWLA/NL | A neighbouring leaf | None described | H4 |

`SELF`, `NH` and `NL` can have these children (H4). The wiki gives only the names. The payloads are those that the inspected clients write:

| Name | What it says | Payload |
|---|---|---|
| NA | The address of the node | A [node address](data-types.md#node-addresses) (W2 to W4) |
| HS | The status of a hub | A number in 16 bits: of leaves or, in one case, of connections (W2, W3). GnucDNA adds the maximum of leaves in 16 bits (W4) |
| GPS | The location | 32 bits: the latitude and the longitude in 16 bits each (W3, W4) |
| NAME | The nickname | A string (W2, W3) |

**The form of a location.** The wiki page about `/CRAWLA` gives no form for a location. Shareaza and g2cd pack a location in the same way in a number of 32 bits. The high 16 bits hold (latitude + 90) × 65535 / 180, and the low 16 bits hold (longitude + 180) × 65535 / 360, both in degrees. The fraction of each result is dropped (W3, S1). When g2cd writes the number in a little-endian packet, the two bytes of the longitude come first. GnucDNA writes the latitude first (W4).

**Other names.** The inspected clients also write names that the wiki page does not list, such as `V` for the [vendor code](../identifiers/vendors.md) (W2, W3) and `CV` for the name and version of the client (W2 to W4). A crawler that reads answers skips the names that it does not know, as with any packet.

## Example

The bytes are synthetic: they are not the output of a client. The hub that answers is at 198.51.100.2. It has one leaf, at 192.0.2.7, and a neighbouring hub at 203.0.113.3, which has 42 leaves. All use port 6346. The addresses are reserved for documentation, and the nickname is invented. The integers are little-endian. [The structure of a packet](packet-structure.md) explains the control byte and the length.

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The crawler asks a hub | `/CRAWLR` | `6C 0C 43 52 41 57 4C 52 20 52 4C 45 41 46 20 52 4E 41 4D 45` |
| V2 | The hub answers | `/CRAWLA` | `6C 49 43 52 41 57 4C 41 5C 21 53 45 4C 46 48 06 4E 41 C6 33 64 02 CA 18 48 02 48 53 01 00 10 48 55 42 58 07 4E 41 4D 45 45 78 61 6D 70 6C 65 4C 10 4E 48 48 06 4E 41 CB 00 71 03 CA 18 48 02 48 53 2A 00 4C 0A 4E 4C 48 06 4E 41 C0 00 02 07 CA 18` |

The [fixtures](../tests/crawler.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | As a crawler, Shareaza sends `/CRAWLR` over UDP with the children `RLEAF`, `RNAME` and `RGPS`, all without a payload. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/CrawlSession.cpp`, `CCrawlSession::SendCrawl`. Writing. |
| W2 | Quazaa writes `/CRAWLA` with `SELF`, `NH` and `NL`. Together, these children hold `NA`, `HS` with the number of leaves in 16 bits, `HUB` or `LEAF`, `NAME`, `V` and `CV`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/datagrams.cpp`, `CDatagrams::onCRAWLR`. Writing. |
| W3 | g2cd writes `/CRAWLA` with `SELF`, `NH` and `NL`. Together, these children hold `NA`, `HS`, `HUB` or `LEAF`, `GPS`, `NAME`, `V` and `CV`. `HS` has 16 bits: the number of connections of g2cd in `SELF`, and the number of leaves in `NH`. `GPS` is the number of 32 bits described above. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Packet.c`, `handle_CRAWLR`, `CRAWLR_callback`; `G2MainServer.c`, `handle_config`. Writing. |
| W4 | GnucDNA writes `/CRAWLA` with `SELF`, `NH` and `NL`. Together, these children hold, among others, `NA`, `HS` with the number of leaves and then the maximum in 16 bits each, `GPS` with the latitude and then the longitude in 16 bits each, and `CV`. In `SELF` it writes `G2HUB` or `G2LEAF`, where the wiki has `HUB` and `LEAF`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_CRAWLA`, `CG2Protocol::Encode_G2CrawlInfo`. Writing. |
| S1 | Shareaza packs the location of its profile in a number of 32 bits with the scale above. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/GProfile.cpp`, `CGProfile::GetPackedGPS`. |

Each row says what the cited code writes at that commit. It does not say that a release sent such a packet or that the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A crawler sends `/CRAWLR` to gather information about the network. A node that receives it should send a `/CRAWLA` with the requested information. The packet has no payload. | History. CRAWLR, revision 2924, sections */CRAWLR*, *Receiving* and *Payload*. |
| H2 | The children of `/CRAWLR` are `RLEAF` for information about leaves, `RNAME` for the nickname, `RGPS` for GPS data and `REXT` for the version. | History. CRAWLR, revision 2924, section *Children*. |
| H3 | `/CRAWLA` answers a `/CRAWLR` with information about the node for a crawler. The packet has no payload. | History. CRAWLA, revision 2923, sections */CRAWLA* and *Payload*. |
| H4 | The children of `/CRAWLA` are `SELF`, described as vendor code and version, with `HUB` or `LEAF` inside it, `NH` for a neighbouring hub and `NL` for a neighbouring leaf. Each of them can have `NA`, `HS`, `GPS` and `NAME`. The page describes no payload for them. | History. CRAWLA, revision 2923, section *Children*. |

## Related pages

[Keeping neighbours informed](neighbour-information.md) covers how neighbours exchange the same kind of information while they are connected. [Asking a hub for other hubs](hub-list-request.md) covers a request for the addresses of hubs alone. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
