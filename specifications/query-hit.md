# Answering a search

A node that finds results for a [search](search.md) answers with a query hit, the packet `/QH2`. This page covers how the packet travels, what it says about the node that sends the results, and how it lists them. The formats come from the wiki (H1 to H17). Three inspected clients write such packets (W1 to W11). R1 to R4 say what three clients read in them.

The tables give every name that the wiki lists inside the packet. [A table of its own](#names-that-clients-add) gives the names that gtk-gnutella and Shareaza add. Names are case-sensitive.

**Status.** Working description. The byte examples are synthetic. The source claims come from reading five clients on 29 and 30 December 2026, each at a pinned commit. No run is recorded.

## How a query hit travels

1. A node receives a query and finds that files match it. If the node is [firewalled](../README.md#words-and-notation) and the query has the child `NAT`, it should not answer. The wiki's reason is that neither side could open a TCP connection to the other ([search#H7](search.md#what-the-wiki-says)).
2. It sends `/QH2` over UDP to the return address in `/Q2/UDP`, or back along the way that the query came. Without a return address, the packet goes back over TCP ([search#H4](search.md#what-the-wiki-says)). A firewalled leaf should give the packet to its hub, which can deliver it more reliably (H1).
3. A node that receives the packet for the search of another node adds one to the hop count and passes the packet on toward the searcher (H1). [Routes to a node or a search](routing.md) says how it finds the way.
4. The searcher reads the results. The GUID in the payload says which search they belong to (H1).

## The payload

The payload has 17 bytes: the hop count in one byte, then the GUID of the search, which is the payload of the [query](search.md#the-query-q2) (H1). The children of the packet come before it.

A hit needs a `GU`, and an `H` with at least one `URN` for each result (H2, H6, H11).

Where a child has children of its own and a payload, the same order holds: its children, a zero byte, then its payload. This is so for `HG` with `SS`, for `PART` with `MT`, and for `DN` when gtk-gnutella adds `P` (W6). [The structure of a packet](packet-structure.md) explains it.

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
| /QH2/G1 | The results come from a Gnutella node | None | H5 |
| /QH2/G1/V | The software of the Gnutella node that converted the packet | A vendor code | H5 |
| /QH2/TLS | The node [supports TLS](../identifiers/tls.md) | None | H16 |

- `GU` is required. The others are optional, and the wiki recommends `NA` (H2).
- `NH` can occur more than once (H3).
- In the wiki, `FW` says that the node cannot accept incoming connections (H3). The tests of two writers differ: gtk-gnutella also sends `FW` when only its test for UDP says that it is firewalled (W1), and Shareaza tests TCP (W4).
- Another node can ask a firewalled node to open the connection: see [asking a node to connect back](push.md), which uses `GU` and `NH`.
- With `G1`, a Gnutella ultrapeer, the hub of that network, made the packet from a query hit of Gnutella. The addresses in `NH` are then Gnutella nodes. The wiki says to send them a push of Gnutella, and not a `/PUSH` (H5).

[Common data types](data-types.md) gives the forms of a node address, a GUID, a string and an integer.

## What the node offers

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /QH2/HG | A hit group: results that share the state of their uploads | The number of the group, one byte | H14 |
| /QH2/HG/SS | The state of the uploads of the group | Seven bytes: the length of the queue in 16 bits, the most uploads at the same time in 8 bits, and the speed in kilobits per second in 32 bits | H14 |
| /QH2/BH | Another node can [browse the files](browse-host.md) of the node | None | H15 |
| /QH2/BUP | Another node can browse the profile of the user | None | H15 |
| /QH2/PCH | The user takes [private chats](chat.md) | None | H15 |
| /QH2/UPRO | The profile of the user | None | H15 |
| /QH2/UPRO/NICK | The nickname of the user | A string | H15 |

All of them are optional. `HG` can occur more than once. The child `G` of a result gives the number of its group, and a result without `G` belongs to group 0. The length of the queue counts the uploads that run and those that wait (H14).

## The results

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /QH2/H | One result | None | H6 |
| /QH2/H/URN | What identifies the file, such as a hash | [A string that names the kind, then the URN in a text or a binary form](#the-hashes-of-a-file) | H11 |
| /QH2/H/DN | The name of the file | [The size and the name, or the name alone](#the-name-and-the-size-of-a-file) | H10 |
| /QH2/H/SZ | The size of the file | An integer of 32 or 64 bits | H10 |
| /QH2/H/URL | Where the file is | Empty when the node has the file itself. Otherwise an absolute URL | H7 |
| /QH2/H/CSC | How many other sources the node knows | An integer of 16 bits | H7 |
| /QH2/H/ALT | Other hosts that have the file | One IPv4 node address of six bytes after another | H8 |
| /QH2/H/PVU | Where a preview is | Empty when the node has the preview itself. Otherwise an absolute URL | H8 |
| /QH2/H/G | The hit group of the result | The number of the group, one byte | H14 |
| /QH2/H/PART | The node has only a part of the file | The number of bytes that it has, 32 bits | H13 |
| /QH2/H/PART/MT | When that part last changed | A UNIX time of 32 bits | H13 |
| /QH2/H/MD | [Metadata](metadata.md) of the file | A string of XML. The XML header is optional | H12 |
| /QH2/H/COM | A comment of the user, a rating or both | A string of XML, such as `<comment rating="4">Good</comment>`. The rating goes from 0 to 5, and the text has no HTML | H12 |
| /QH2/H/CT | When the file was created | A UNIX time in an integer of variable length | H12 |
| /QH2/H/ID | The number of the file at the node | An integer of 32 bits | H12 |
| /QH2/MD | Metadata of one or more results | A string with one or more XML documents, each with its XML header | H9 |

- Each result needs at least one `URN`, and can have more (H11).
- In the wiki, `PART` goes with a `URL` that leads to a part of the file, and has 32 bits (H13). gtk-gnutella writes `PART` only with a `URL` (W11). Shareaza writes it in each result for a file that it is downloading, also without a `URL` (W9). Both write 64 bits when the number needs them.
- The query says with `/Q2/I` which kinds of information it wants. Without it, a node sends all that it reasonably can. It gives the usual URNs in both cases ([search#H7](search.md#what-the-wiki-says)). When the query asked for `URL`, a node sends `URL` if it has one to give, and `CSC` if it knows other sources. It sends `ALT` when the query asked for `A` (H7, H8). It sends `DN`, `MD` and `COM` when the query asked for them and it has them (H10, H12).
- A node can describe a file that it does not have. If the query asked for `URL` and the result has none, the node may not have the file (H7).
- A file that the node has itself can be requested over HTTP by its URN (H7).
- In `/QH2/MD`, the attribute `index` gives the number of the result, and the first `/QH2/H` has number 0 (H9).
- `ID` is for the answer to a request to [browse a node](browse-host.md). A search result does not normally have it (H12).

Integers are little-endian, unless the outermost packet says otherwise ([data-types#H1](data-types.md#what-the-wiki-says)). An integer of variable length [leaves out its most significant zero bytes](data-types.md#integers-and-times): this is how gtk-gnutella writes `CT` and `UP` (W6, W11).

## The name and the size of a file

The size goes in one of two places (H10):

- **In `DN`.** The payload is the size in 32 bits, then the name.
- **In `SZ`.** The payload of `SZ` is the size, in 32 or 64 bits. `DN` then holds the name alone.

In the wiki, whether a result has `SZ` decides which form its `DN` has (H10). So look for `SZ` before you read `DN`.

When Shareaza and gtk-gnutella write `DN`, they use the first form if the size fits in 32 bits, and the second form, with 64 bits, if it does not. Without `DN`, they write no size (W5, W8, W9). GnucDNA writes `SZ` in each result, and when it writes `DN` it still puts four zero bytes before the name (W7). H10 and W7 differ on this point.

## The hashes of a file

The payload of `URN` starts with a string that names the kind of hash. In what gtk-gnutella and Shareaza write, one zero byte follows, and then the bytes of the hash or hashes (W5, W8). The wiki gives these strings and sizes (H11):

| String | Hash |
|---|---|
| `bitprint` or `bp` | SHA-1, 20 bytes, then the TigerTree root, 24 bytes |
| `sha1` | SHA-1, 20 bytes |
| `tree:tiger/` or `ttr` | TigerTree root, 24 bytes |
| `md5` | MD5, 16 bytes |
| `ed2k` | eD2k root hash, a compound MD4, 16 bytes |

The wiki allows a text form of the URN too, and recommends 8-bit characters for it (H11).

## Examples of a hash

V2 and V3 are synthetic: they are not the output of a client, and their hashes are invented. Each is a `/QH2/H/URN` alone. The first five bytes are the control byte `50`, the length of the payload and the name `URN`.

| ID | String | Bytes |
|---|---|---|
| V2 | `sha1` | `50 19 55 52 4E 73 68 61 31 00 31 38 3F 46 4D 54 5B 62 69 70 77 7E 85 8C 93 9A A1 A8 AF B6` |
| V3 | `bp` | `50 2F 55 52 4E 62 70 00 C4 BF BA B5 B0 AB A6 A1 9C 97 92 8D 88 83 7E 79 74 6F 6A 65 5A 65 70 7B 86 91 9C A7 B2 BD C8 D3 DE E9 F4 FF 0A 15 20 2B 36 41 4C 57` |

The [fixtures](../tests/urn-in-hits.json) hold the same bytes with their names and payloads.

## Names that clients add

The wiki page *QH2* does not have these names (H17):

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /QH2/UNSTA | The node does not count its uploads as stable yet | None | W10 |
| /QH2/UP | [The uptime of the node](../identifiers/node-uptime.md) | An integer of variable length, in seconds | W6 |
| /QH2/gtkgV | The build of gtk-gnutella that sends the packet | A binary structure, described below | W6 |
| /QH2/H/BOGUS | The file is marked as bogus at the node | None | W8 |
| /QH2/H/COLLECT | The file is a collection | None | W8 |
| /QH2/H/DN/P | The directory of the file, relative to the shared directory | A string | W6 |

`gtkgV` holds these fields in this order (W6):

1. The format version, in one byte.
2. The major version, the minor version, the patch level and the revision character of the program, one byte each.
3. The release date and the build number, 32 bits each. They are big-endian.
4. Flags, in one byte.
5. The number of hexadecimal digits of the source revision that the program knows, in one byte. Then the revision in binary, with two digits in each byte.
6. The operating system, in one byte.

In `URN`, Shareaza also writes the string `btih`, with the 20 bytes of a BitTorrent info hash (W8). A row in this table does not reserve a name.

## Example

The bytes are synthetic: they are not the output of a client. V1 is a whole packet. It answers the query in [the example of a search](search.md#examples): the GUID of the search is the same. The query has no `/Q2/I`, so the node gives the name and the location of the file too. The hop count is 0, because no node has forwarded the packet yet. The node is at 192.0.2.7, is firewalled, and is connected to a hub at 198.51.100.2. Both use port 6346. The addresses are reserved for documentation. The GUID of the node and the SHA-1 are invented. The one result is the file `example.txt` of 1000 bytes. The node has the file and knows two other sources. The integers are little-endian. [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte between the children and the payload.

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
| W4 | Shareaza writes `GU`, `NA` and `V`, `FW` when its test for TCP says that it is firewalled, and an `NH` for each G2 neighbour that is not a leaf. It leaves the `NH` out when it does not get access to its list of connections within 50 ms. `NA` has six bytes, or 24 when it has an IPv6 address and a port to give with it: the IPv4 address and port, then the IPv6 address and port. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::CreatePacketG2`; `shareaza/G2HitAddress.h`, `G2HitAddress::Length`. Writing. |
| W5 | In each `H`, gtk-gnutella writes one `URN`: `bp` with the SHA-1 and the TigerTree root when it knows the second, and otherwise `sha1` with the SHA-1. One zero byte stands between the string and the hash. It writes `DN` when the query asked for it, or has no `/Q2/I`. When it writes `DN` and the size fits in 32 bits, `DN` holds the size and the name. When it writes `DN` and the size does not fit, `DN` holds the name alone and `SZ` the size in 64 bits. Without `DN` it writes neither. The integers are little-endian. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`, `G2_URN_BITPRINT`, `G2_URN_SHA1`; `src/core/g2/node.c`, `g2_node_handle_q2`, `G2_Q2_F_DFLT`; `src/core/search.c`, `search_request`. Writing. |
| W6 | gtk-gnutella adds `UP` to each `/QH2`. It adds `gtkgV` when it judges that the query came from gtk-gnutella, and to every `/QH2` that `g2_build_qh2_results` builds. It adds `P` to `DN` when it has a relative path for the file and the setting `search_results_expose_relative_paths` is on. The setting is off by default, and a change takes full effect after the shared files are scanned again. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_start`, `g2_build_add_gtkgv`, `g2_build_qh2_results`, `g2_build_qh2_add`, `g2_build_add_uptime`; `src/lib/misc.h`, `vlint_encode`; `src/core/ggep_type.c`, `ggept_gtkgv_build`; `src/core/share.c`, `shared_file_relative_path`; `src/if/gnet_props.ag`, `search_results_expose_relative_paths`. Writing. |
| W7 | GnucDNA writes an `HG` with its `SS` for each hit group. In each `H` it writes `SZ` with 64 bits, copied as they are in memory. When it writes `DN`, four zero bytes come before the name. It writes `MD` when it has metadata, and `G` and `ID` when they are not zero. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QH2`. Writing. |
| W8 | The flags `m_bWantDN`, `m_bWantURL`, `m_bWantXML` and `m_bWantCOM`, which say what the query wants, start set. For a file in its library, Shareaza writes a `URN` for each kind of hash that it knows: `bp`, or `ttr` or `sha1` when it has only one of the two, and `ed2k`, `btih` and `md5`. One zero byte stands between the string and the hash. It always writes `G`, with 0 when it finds no upload queue for the file. When the query asked for `DN`, it writes the name and the size as in W5, and `COLLECT` when the file has the extension of a collection and is not marked as bogus. When the query asked for `URL`, it writes an empty `URL`, `CSC` when it knows other sources, and an empty `PVU` when it can give a preview. When the query asked for `MD` or `COM`, it writes them if it has them. A `COM` without a rating has no attribute `rating`. When the query asked for `COM`, it also writes `BOGUS` for a file that is marked as bogus. The answer to a request to browse is written as if the query had asked for all of these, and adds `ID`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::AddHitG2`; `shareaza/QuerySearch.cpp`, `CQuerySearch::CQuerySearch`. Writing. |
| W9 | Shareaza also answers with files that it is downloading when `m_bWantPFS`, its flag for partial files, is set for the query. This flag starts set too. The download must be shared and match the query, and it must be a torrent or already have some bytes. It writes the hashes, and the name, the size and an empty `URL` when the query asked for them. It always writes `PART`, with the number of bytes that it has, in 32 bits, or in 64 bits when the number needs them. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::ExecutePartialFiles`, `CLocalSearch::IsValidForHit` for a download, `CLocalSearch::AddHitG2`; `shareaza/Download.cpp`, `CDownload::IsStarted`; `shareaza/QuerySearch.cpp`, `CQuerySearch::CQuerySearch`. Writing. |
| W10 | Shareaza writes an `HG` with its `SS` for each of its upload queues, numbered from 1. It writes `UNSTA` while its flag for stable uploads is off. The flag starts off, and the end of an upload over HTTP sets it. `UPRO` with `NICK`, `BUP`, `BH` and `PCH` depend on settings of the user. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::CreatePacketG2`; `shareaza/Uploads.cpp`, `CUploads::CUploads`, `CUploads::SetStable`; `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::OnCompleted`. Writing. |
| W11 | gtk-gnutella writes `BH` when browsing is on, and `TLS` when it supports TLS. When the query asked for `URL`, or has no `/Q2/I`, it also writes `CT` when it knows the time, and `PART` with `MT` for a file that it has only in part. `PART` has 32 bits, or 64 when the number needs them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_start`, `g2_build_add_browsable`, `g2_build_add_tls`, `g2_build_qh2_add`; `src/core/g2/node.c`, `g2_node_handle_q2`, `G2_Q2_F_DFLT`; `src/core/search.c`, `search_request`; `src/lib/misc.h`, `vlint_encode`. Writing. |

Each row says what the cited code writes at the cited commit. It does not say that a release sent such a packet or that the network carries it.

The wiki page about data types gives six bytes for an IPv4 node address ([data-types#H3](data-types.md#what-the-wiki-says)). It does not give the form with 18 bytes in W1 or the one with 24 bytes in W4.

## What three clients read

gtk-gnutella, Quazaa and Sharelin all read `GU`, `NA`, `NH` and `H` from `/QH2`, and `URN`, `DN` and `SZ` from each `H` (R1 to R4). All three read the hash strings `sha1` and `bp` (R2 to R4).

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | gtk-gnutella reads `BH`, `FW`, `GU`, `H`, `HN`, `NA`, `NH`, `TLS`, `V` and `gtkgV` from `/QH2`. It reads the form of `NA` and `NH` with six bytes, and a `V` of four bytes. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/search.c`, `g2_qh2_children`, `get_g2_results_set`; `src/core/g2/node.c`, `g2_node_parse_address`. Reading. |
| R2 | In each `H`, gtk-gnutella reads `ALT`, `CT`, `DN` with its child `P`, `PART` with its child `MT`, `SZ`, an empty `URL`, and `URN`. It reads `SZ`, `CT` and the payload of `PART` as integers of up to eight bytes. In `URN` it reads `sha1`, `bp`, `bitprint`, `ttr` and `tree:tiger/`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/search.c`, `g2_qh2_h_children`, `g2_qh2_urn`, `get_g2_results_record`. Reading. |
| R3 | Quazaa reads `NA`, `GU`, `NH`, `V` and `H` from `/QH2`. It reads `NA` and `NH` with an IPv4 address in six bytes, or with an IPv6 address in 18. In each `H` it reads `URN`, a `URL` that is not empty, `DN`, `MD`, `SZ` with 32 or 64 bits, `CSC` with 16 bits, and the first 32 bits of `PART`. In `URN` it reads `sha1`, and the SHA-1 of a `bp`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhit.cpp`, `CQueryHit::readInfo`, `CQueryHit::readPacket`. Reading. |
| R4 | Sharelin reads `GU`, `NA`, `H`, `NH`, the `NICK` in `UPRO` and the speed in the `SS` of `HG` from `/QH2`. It reads an IPv4 address and a port from `NA` and `NH`. In each `H` it reads `URN`, `DN`, and `SZ` with 32 or 64 bits. In `URN` it reads `sha1`, `bp`, `ttr`, `tree:tiger/`, `md5` and `ed2k`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/search/searcher_impl.cpp`, `SearcherImpl::hit`, `TranslateHit`; `src/g2tools.cpp`, `extractUrn`. Reading. |

Each row says which names and forms the cited code reads at the cited commit. It does not say that a release did so.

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
| H10 | `/QH2/H/DN` holds the size in 32 bits, then a string that describes the object. When `/QH2/H/SZ` is present, `DN` has no size in front. `DN` should be sent if it was requested and is available. `/QH2/H/SZ` holds the size in 32 or 64 bits, and should be sent if `DN` was requested and the size is not in `DN`. | History. QH2, revision 85152, sections *QH2/H/DN* and */QH2/H/SZ*. |
| H11 | At least one `/QH2/H/URN` is required, and more are optional. The payload is a string that names the family, then the URN in a text or a binary form. A text form should be 8-bit. The page gives the strings and the sizes in the table above. | History. QH2, revision 85152, section */QH2/H/URN*. |
| H12 | `/QH2/H/MD` holds a string of XML, with an optional XML header, and should be sent if it was requested and is available. `/QH2/H/COM` holds an XML element `comment` with a rating from 0 to 5 and a text that may not have HTML. It is sent if a comment is available and was requested. `/QH2/H/CT` holds a UNIX time in an encoding of variable length. `/QH2/H/ID` holds a 32-bit integer that identifies the object on the system of the sender. It is used in answers to browsing and not normally in search results. | History. QH2, revision 85152, sections */QH2/H/MD*, */QH2/H/COM*, */QH2/H/CT* and */QH2/H/ID*. |
| H13 | `/QH2/H/PART` says that the sender has only a part of the object. It is sent when `/QH2/H/URL` is present and leads to only a part. It holds the number of bytes available in 32 bits. Its child `MT` holds the UNIX time in 32 bits when the partial file last changed. | History. QH2, revision 85152, section */QH2/H/PART*. |
| H14 | `/QH2/HG` holds the number of a hit group in one byte. It is optional and can occur more than once. `/QH2/HG/SS` holds the length of the queue with the transfers that run (16 bits), the capacity (8 bits) and the speed in kilobits per second (32 bits). `/QH2/H/G` holds the number of the group of a hit in one byte, and is sent for a group other than zero. A hit without it belongs to group zero. | History. QH2, revision 85152, sections */QH2/HG*, */QH2/HG/SS* and */QH2/H/G*. |
| H15 | `/QH2/BH` says that the node supports browsing, and is for a node that can answer requests to browse with the content type `application/x-gnutella2`. `/QH2/BUP` says that its user profile can be browsed, and `/QH2/PCH` that it supports private chat. They have no payload. `/QH2/UPRO` describes the user and has no payload. Its child `/QH2/UPRO/NICK` holds the nickname as a string. | History. QH2, revision 85152, sections */QH2/BH*, */QH2/BUP*, */QH2/PCH*, */QH2/UPRO* and */QH2/UPRO/NICK*. |
| H16 | `/QH2/TLS` says that the node supports TLS connections. A node sends it when it can open and accept them. It has no payload. | History. QH2, revision 85152, section */QH2/TLS*. |
| H17 | The page does not have the names `UNSTA`, `UP`, `gtkgV`, `BOGUS`, `COLLECT` and `P`. The same is true of every other revision in the 2023 export. | History. QH2, revision 85152, sections *Children* and all others. |

## Related pages

[A first search, step by step](first-search.md) shows this query hit on its way to the searcher. [Searching through hubs](search.md) covers the query. [Metadata in searches and results](metadata.md) covers the XML in `MD`. [Asking a node to connect back](push.md) covers the case of a firewalled node. [Downloading a file](download.md) says how to fetch a result. [Another page](../archive/names-in-hits.md) gives the revisions of the wiki that first list and describe each name. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page and the clients.
