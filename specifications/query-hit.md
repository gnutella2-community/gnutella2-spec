# Answering a search

A node that finds results for a [search](search.md) answers with a query hit, the packet `/QH2`. This page covers how the packet travels, what it says about the node that sends the results, and how it lists them. The formats come from the wiki (H1 to H9). Three inspected clients write such packets (W1 to W4).

Other pages cover some of the names inside the packet: [the file in a query hit](../identifiers/file-in-hits.md), [what a host offers](../identifiers/host-offers-in-hits.md), [the TLS child](../identifiers/tls.md) and [names that gtk-gnutella adds](../identifiers/gtk-gnutella-in-hits.md).

**Status.** Working description. The byte example is synthetic. The source claims come from reading three clients on 29 December 2026, each at a pinned commit. No run is recorded.

## How a query hit travels

1. A node receives a query and finds that files match it. If the node is [firewalled](search.md#common-payloads) and the query has the child `NAT`, it should not answer: neither side could connect to the other ([search#H7](search.md#what-the-wiki-says)).
2. It sends `/QH2` over UDP to the return address in `/Q2/UDP`, or back along the way that the query came. Without a return address, the packet goes back over TCP ([search#H4](search.md#what-the-wiki-says)). A firewalled leaf should give the packet to its hub, which can deliver it more reliably (H1).
3. A node that receives the packet for the search of another node adds one to the hop count and passes the packet on toward the searcher (H1).
4. The searcher reads the results. The GUID in the payload says which search they belong to (H1).

## The payload

The payload has 17 bytes: the hop count in one byte, then the GUID of the search, which is the payload of the [query](search.md#the-query-q2) (H1).

## The node that sends the results

These children of `/QH2` say who sends the results and how to reach that node:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /QH2/GU | The GUID of the node | 16 bytes | H2 |
| /QH2/NA | The address of the node | A node address | H2 |
| /QH2/FW | The node is firewalled | None | H3 |
| /QH2/NH | A hub that the node is connected to | A node address | H3 |
| /QH2/HN | The DNS name of the node | A string without a zero byte at its end | H4 |
| /QH2/V | The software of the node | A [vendor code](../identifiers/vendors.md) of four bytes | H2 |
| /QH2/G1 | The results come from a Gnutella node | None. A child `V` can give the vendor code of the node that converted the packet | H5 |

- `GU` is required. The others are optional, and the wiki recommends `NA` (H2).
- `NH` can occur more than once (H3).
- In the wiki, `FW` says that the node cannot accept incoming connections (H3). The tests of two writers differ: gtk-gnutella also sends `FW` when only its test for UDP says that it is firewalled (W1), and Shareaza tests TCP (W4).
- Another node can ask a firewalled node to open the connection: see [asking a node to connect back](push.md), which uses `GU` and `NH`.
- With `G1`, a Gnutella ultrapeer, the hub of that network, made the packet from a query hit of Gnutella. The addresses in `NH` are then Gnutella nodes. The wiki says to send them a push of Gnutella, and not a `/PUSH` (H5).

[Common payloads](search.md#common-payloads) gives the forms of a node address, a GUID and a string.

## The results

Each `/QH2/H` describes one result and has no payload of its own. It needs at least one `URN`, and can have more (H6). [The file in a query hit](../identifiers/file-in-hits.md) covers its name, its size and its hashes. These children say where the file and a preview of it are:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /QH2/H/URL | Where the file is | Empty when the node has the file itself. Otherwise an absolute URL | H7 |
| /QH2/H/CSC | How many other sources the node knows | An integer of 16 bits | H7 |
| /QH2/H/ALT | Other hosts that have the file | One IPv4 node address of six bytes after another | H8 |
| /QH2/H/PVU | Where a preview is | Empty when the node has the preview itself. Otherwise an absolute URL | H8 |

- The query says with `/Q2/I` which kinds of information it wants. Without it, a node sends all that it reasonably can. It gives the usual URNs in both cases ([search#H7](search.md#what-the-wiki-says)). When the query asked for `URL`, a node sends `URL` if it has one to give, and `CSC` if it knows other sources. It sends `ALT` when the query asked for `A` (H7, H8).
- A node can describe a file that it does not have. If the query asked for `URL` and the result has none, the node may not have the file (H7).
- A file that the node has itself can be requested over HTTP by its URN (H7).

`/QH2/MD` gives metadata for one or more results. It holds one or more XML documents. In them, the attribute `index` gives the number of the result, and the first `/QH2/H` has number 0 (H9).

## Example

The bytes are synthetic: they are not the output of a client. The packet answers the query in [the example of a search](search.md#examples): the GUID of the search is the same. The query has no `/Q2/I`, so the node gives the name and the location of the file too. The hop count is 0, because no node has forwarded the packet yet. The node is at 192.0.2.7, is firewalled, and is connected to a hub at 198.51.100.2. Both use port 6346. The addresses are reserved for documentation. The GUID of the node and the SHA-1 are invented. The one result is the file `example.txt` of 1000 bytes. The node has the file and knows two other sources. The integers are little-endian. [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte between the children and the payload.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/QH2` | `54 7C 51 48 32 48 10 47 55 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 48 06 4E 41 C0 00 02 07 CA 18 08 46 57 48 06 4E 48 C6 33 64 02 CA 18 44 3C 48 50 19 55 52 4E 73 68 61 31 00 40 41 42 43 44 45 46 47 48 49 4A 4B 4C 4D 4E 4F 50 51 52 53 48 0F 44 4E E8 03 00 00 65 78 61 6D 70 6C 65 2E 74 78 74 10 55 52 4C 50 02 43 53 43 02 00 00 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |

The [fixture](../tests/query-hit.json) holds the same bytes with their names and payloads. `tools/check.py` builds the bytes from it and compares them with the page. Over UDP, the packet follows [the header of a datagram](udp-header.md).

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | gtk-gnutella writes `NA`, `GU` and `V` in each `/QH2`. When it is firewalled for TCP or for UDP, it adds `FW`, and an `NH` for each G2 node that it is connected to and whose address it knows. It adds `HN` when it is not firewalled for TCP, a host name is set, and the setting to give it is on. An address has six bytes for IPv4, or 18 for IPv6. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_start`, `g2_build_add_host`, `g2_build_add_firewalled`, `g2_build_add_neighbours`, `g2_build_add_hostname`. Writing. |
| W2 | When the query asked for URLs, or has no `/Q2/I`, gtk-gnutella writes an empty `URL`, and `CSC` when it knows other sources. When the query asked for alternate locations, it takes up to 16 that it knows and writes the IPv4 addresses and ports among them in `ALT`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`; `src/core/g2/node.c`, `g2_node_handle_q2`, `G2_Q2_F_DFLT`; `src/core/search.c`, `search_request`. Writing. |
| W3 | GnucDNA writes the hop count and the GUID of the search as the payload. It writes `GU`, `NA`, an `NH` for each hub in its list, `V`, and `FW` when it is firewalled. In each `H` it writes `URL`, empty when it has no text for it, and `CSC` when the number is not zero. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QH2`. Writing. |
| W4 | Shareaza writes `GU`, `NA` and `V`, `FW` when its test for TCP says that it is firewalled, and an `NH` for each G2 hub that it is connected to. `NA` has six bytes, or 24 when it has an IPv6 address and a port to give with it: the IPv4 address and port, then the IPv6 address and port. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/LocalSearch.cpp`, `CLocalSearch::CreatePacketG2`; `shareaza/G2HitAddress.h`, `G2HitAddress::Length`. Writing. |

Each row says what the cited code writes at the cited commit. It does not say that a release sent such a packet or that the network carries it. The rows are about the names in the tables of this page.

The wiki page about data types gives six bytes for an IPv4 node address ([search#H14](search.md#what-the-wiki-says)). It does not give the form with 18 bytes in W1 or the one with 24 bytes in W4.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A node sends `/QH2` when a query matches one or more objects, to the return address in the query or back along the delivery chain. Firewalled leaves are advised to give it to their hub. The payload is a hop count of one byte and the GUID of the search. A receiver compares the GUID with its own searches. If the search is not its own, it raises the hop count and forwards the packet. | History. QH2, revision 85152, sections *Sending*, *Receiving* and *Payload*. |
| H2 | `/QH2/GU` holds the GUID of the sending node and is required. `/QH2/NA` holds its node address, and is optional but recommended. `/QH2/V` holds a vendor code of four characters and is optional. | History. QH2, revision 85152, sections */QH2/GU*, */QH2/NA* and */QH2/V*. |
| H3 | `/QH2/FW` has no payload, and is sent only when the node cannot accept incoming connections. `/QH2/NH` holds the node address of a hub to which the sending leaf is connected. It is optional and can occur more than once. It gives a contact point for a leaf that may be firewalled. | History. QH2, revision 85152, sections */QH2/FW* and */QH2/NH*. |
| H4 | `/QH2/HN` holds the DNS host name of the node, without a zero byte at the end and without a port. It is meant for a node whose IP address changes. | History. QH2, revision 85152, section */QH2/HN*. |
| H5 | `/QH2/G1` has no payload. A Gnutella ultrapeer adds it when it makes the packet from a Gnutella query hit, and sets the hop count to 1. The `/QH2/NH` children then refer to Gnutella nodes, which should get a Gnutella push and not a `/PUSH`. Its child `V` holds the vendor code of the node that relays. | History. QH2, revision 85152, section */QH2/G1*. |
| H6 | Each `/QH2/H` describes one object that matched. It has no payload defined. At least one `/QH2/H/URN` is required in it, and more are optional. | History. QH2, revision 85152, sections */QH2/H* and */QH2/H/URN*. |
| H7 | `/QH2/H/URL` holds an absolute URL. An empty payload says that the sender has the object, which can be fetched over HTTP with the `uri-res` resolver. The child should be sent if it was requested and there is a URL to give. If it was requested and is absent, the sender may not have the object. `/QH2/H/CSC` holds the number of cached sources in 16 bits, and is sent when the query asked for URLs and there are any. | History. QH2, revision 85152, sections */QH2/H/URL* and */QH2/H/CSC*. |
| H8 | `/QH2/H/ALT` holds IPv4 addresses with their ports, six bytes each, of hosts that have the file and are not firewalled. They can be G2 or Gnutella hosts. It is sent when `/Q2/I` has the string `A`. `/QH2/H/PVU` holds an absolute URL of a preview, or nothing when the sender has a preview itself. | History. QH2, revision 85152, sections */QH2/H/ALT* and */QH2/H/PVU*. |
| H9 | `/QH2/MD` holds a string with one or more XML documents, each with its own XML header. The attribute `index` of an entry gives the number of the `/QH2/H` that it describes, counted from zero. | History. QH2, revision 85152, section */QH2/MD*. |

## Related pages

[Searching through hubs](search.md) covers the query. [Asking a node to connect back](push.md) covers the case of a firewalled node. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page and the clients.
