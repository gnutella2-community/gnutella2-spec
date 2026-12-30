# Asking a hub for other hubs

A node that knows the address of one hub can ask it for others. It sends the request `/KHLR`, and the hub answers over UDP with `/KHLA`. The wiki describes the answer (H1 to H6). It gives no format for the request: neither [wiki export](../sources.md#wiki-exports) has a page about `/KHLR`, and about its content the page *KHLA* only says that it has an identifier (H2). The form of the request on this page is inferred (B1, B2).

For two nodes that have a TCP connection, the wiki describes another packet, `/KHL`, which should be sent at regular intervals ([khl#H1](../identifiers/khl.md#in-the-wiki)). See [keeping neighbours informed](neighbour-information.md).

**Status.** Working description. The byte examples are synthetic. The source claim comes from reading one client on 29 December 2026, at a pinned commit. No run is recorded.

## The exchange

1. The node sends `/KHLR` to the hub, with an identifier (H2) of 16 bytes (B1). This page sends it over UDP (B2).
2. The hub answers over UDP with `/KHLA`. It should repeat the identifier, and it lists the hubs that it is connected to and hubs from its cache, the list of hubs that it has stored (H1, H2, H4, H5).
3. When the answer has an identifier, the node compares it with the one in its request. The two must be the same (H2).
4. The node adds the hubs to those that it knows (H1). With `TS`, it can correct the times in the list, as [below](#times).

The wiki does not say how `/KHLR` holds the identifier. This page puts it in a child named `UKHLID`, as in the answer (B1).

## The answer: /KHLA

The packet has no payload of its own. The wiki lists these children:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /KHLA/UKHLID | The unique identifier of the request | 16 bytes, such as a GUID | H2 |
| /KHLA/YOURIP | The IP address of the node that asked | Listed without a description of its form | H6 |
| /KHLA/URL | A URL of UKHL services, for starting up. UKHL is the wiki's name for the feature that `/KHLA` belongs to | Listed without a description of its form | H6 |
| /KHLA/TS | The time at the hub that answers | A UNIX time of 32 bits | H3 |
| /KHLA/NH | A hub that the answering hub is connected to | A node address | H4 |
| /KHLA/CH | A hub from the cache | A node address, then the time when the hub was last seen, in 32 bits | H5 |

The answer should have one `NH` for each neighbouring hub, possibly without the node that asked. It can have any number of `CH`, as space allows. These should be hubs seen recently and previously unknown, and not hubs of the local cluster. `UKHLID` and `TS` are optional but recommended (H2 to H5). [Common data types](data-types.md) gives the form of an integer and of a node address for IPv4.

Each `NH` and each `CH` can have these children, all of them optional (H4, H5):

| Name | What it says | Payload |
|---|---|---|
| GU | The GUID of the hub | 16 bytes |
| V | The software of the hub | A [vendor code](../identifiers/vendors.md) of four bytes |
| LS | The files of the hub and of its leaves | Two integers of 32 bits: the number of files, then their size in KB |
| HS | The leaves of the hub | Two integers of 16 bits: the number of leaves, then the maximum |

`LS` and `HS` can become longer in the future, so a reader takes the bytes that it knows and accepts more. The wiki considers these children less useful in a `CH`, because they are probably out of date (H4, H5).

### Times

The clocks of the two nodes can differ. The time in a `CH` comes from the clock of the hub that answers, and `TS` gives the present time on the same clock. The node subtracts the time in `CH` from `TS`. The result is how long ago the hub was seen. To get the time on its own clock, the node subtracts this age from its present time (H3, H5).

The time in a `CH` is always the last four bytes of the payload. The wiki says that a node address has a variable length, so a reader takes the time from the end (H5).

## Examples

The bytes are synthetic: they are not the output of a client. The hub that answers is connected to a hub at 198.51.100.2, which has 42 leaves and accepts 300. Its cache has a hub at 203.0.113.3, which it saw five minutes before it answered. Both use port 6346. The addresses are reserved for documentation. The identifier is invented. The time in `TS` is 2026-01-01 00:00:00 UTC, and the time in `CH` is 2025-12-31 23:55:00 UTC. The integers are little-endian. [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte between the children and the payload.

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The request, as this page infers it | `/KHLR` | `5C 18 4B 48 4C 52 68 10 55 4B 48 4C 49 44 20 21 22 23 24 25 26 27 28 29 2A 2B 2C 2D 2E 2F` |
| V2 | The answer | `/KHLA` | `5C 41 4B 48 4C 41 68 10 55 4B 48 4C 49 44 20 21 22 23 24 25 26 27 28 29 2A 2B 2C 2D 2E 2F 48 04 54 53 00 B9 55 69 4C 0F 4E 48 48 04 48 53 2A 00 2C 01 00 C6 33 64 02 CA 18 48 0A 43 48 CB 00 71 03 CA 18 D4 B7 55 69` |

Over UDP, each packet follows [the header of a datagram](udp-header.md). The [fixtures](../tests/hub-list-request.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What one client defines

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | gtk-gnutella has both names in its table of packets, and a function that gives the request for each type of answer returns `/KHLR` for `/KHLA`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/msg.c`, `g2_msg_symbolic_names`; `src/core/g2/rpc.c`, `g2_rpc_send_type`. Definition. |

The row records a definition. It does not say that the client sends either packet.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/KHLA` answers `/KHLR` with a list of known hubs. It should be sent through UDP when a `/KHLR` arrives. The receiver should store the hubs. The packet has no payload. | History. KHLA, revision 2938, sections */KHLA*, *Sending*, *Receiving* and *Payload*. |
| H2 | `/KHLA/UKHLID` holds a unique identifier of 16 bytes, such as a GUID, which must be the one that the corresponding `/KHLR` had. The node that asked should compare the two. The child is optional but recommended. | History. KHLA, revision 2938, section */KHLA/UKHLID*. |
| H3 | `/KHLA/TS` holds the current UNIX time of the sender in 32 bits. It can be used to adjust the other times in the packet. The child is optional but recommended. | History. KHLA, revision 2938, section */KHLA/TS*. |
| H4 | There should be one `/KHLA/NH` for each neighbouring hub, possibly without the one that receives the packet. It holds the node address. Its children `GU`, `V`, `LS` and `HS` are optional. The payloads of `LS` and `HS` may grow. | History. KHLA, revision 2938, section */KHLA/NH* and those of its children. |
| H5 | `/KHLA/CH` holds the node address of a cached hub, then the time when it was last seen, in 32 bits. The last four bytes are the time, because the address has a variable length. Any number can be included, limited by space and by the cache. The hubs should have a recent time and be previously unknown, and should not be hubs of the local cluster. The children are those of `NH`, and matter less here. | History. KHLA, revision 2938, section */KHLA/CH* and those of its children. |
| H6 | `/KHLA/YOURIP` is the IP address of the requester. `/KHLA/URL` is a URL of UKHL services for starting up. Neither has a section of its own. The wiki page uses the name UKHL for the feature that `/KHLA` belongs to. | History. KHLA, revision 2938, sections */KHLA* and *Children*. |

## What this page infers

| ID | Claim | Kind and evidence |
|---|---|---|
| B1 | In the exchange that the wiki describes, `/KHLR` holds the identifier in a child named `UKHLID`, with a payload of 16 bytes, and has no payload of its own. | Inferred from H2. The wiki says that the identifier must be the one that the request had, and describes the child only for the answer. |
| B2 | In that exchange, `/KHLR` goes over UDP. | Inferred from H1. The wiki says that the answer goes over UDP, and does not say how the request goes. |

## Related pages

[Finding hubs and keeping connections](connections.md) says where a node can get the addresses of candidate hubs. [Searching through hubs](search.md) says how it uses the hubs that it knows. [Root packets and names](../identifiers/packets.md) lists the root names that the wiki lists. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
