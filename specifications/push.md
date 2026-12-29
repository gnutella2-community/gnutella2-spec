# Asking a node to connect back

A node that cannot accept an incoming TCP connection may still be able to open one. On this page, *firewalled* means only that. [Common payloads](search.md#common-payloads) gives the wider meaning. The packet `/PUSH` asks such a node to connect to the address that the packet gives. This page covers the packet, how it reaches the node through a hub, and the first line that the node sends on the new connection. The formats come from the wiki (H1 to H5). Three inspected clients write the packet (W1 to W3).

**Status.** Working description. The byte example is synthetic. The source claims come from reading three clients on 29 December 2026, each at a pinned commit. No run is recorded.

## The steps

In these steps, node A wants a file from node B, and B is firewalled. A can accept connections.

1. A has a [query hit](query-hit.md) from B. It holds the GUID of B in `GU`, and the address of at least one hub of B in `NH`. It has no `G1`: with `G1`, the nodes in `NH` belong to Gnutella and should get a push of that network ([query-hit#H5](query-hit.md#what-the-wiki-says)).
2. A sends `/PUSH` to a hub of B. The packet holds the address of A, and the GUID of B in the child `TO` (H1, H2, H3).
3. The hub finds B by its GUID and forwards the packet to it over their connection (H3).
4. B opens a TCP connection to the address of A, and sends the [push handshake](#the-push-handshake) (H1, H4).
5. A uses the connection as if it had opened it, for example to request the file (H4).

A hub can also send `/PUSH` to one of its own leaves. The packet then needs no `TO`. The payload still gives the address to connect to (H1, H2).

## The packet: /PUSH

The payload is the node address to connect to (H2). [Common payloads](search.md#common-payloads) gives its form.

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /PUSH/TO | The node that the packet is for | The GUID of the node, 16 bytes | H3 |
| /PUSH/TLS | The node that sends the packet accepts TLS connections | None. See [the TLS child](../identifiers/tls.md) | H2 |

## Forwarding an addressed packet

`TO` is not special to `/PUSH`. Any root packet can have it, and is then an addressed packet. `TO` is the first child of the packet (H3). A node that receives a packet for another node passes it on to that node, or toward it, and does not act on it. The wiki limits the forwarding (H3):

| The packet came | The node can forward it |
|---|---|
| From a leaf over TCP | Anywhere |
| From a hub | To a leaf only |
| Over UDP | Not over UDP |

A type of packet can have rules of its own, which then take the place of these (H3).

## The push handshake

The node that opens the connection sends its own GUID as 32 hexadecimal digits, between `PUSH guid:` and an empty line. Each line ends with a carriage return and a line feed (H4). For the node in the example below:

```text
PUSH guid:303132333435363738393A3B3C3D3E3F

```

The handshake does not say what the connection is for. It can serve for anything that a TCP connection between two nodes serves for (H4).

The wiki advises a client to accept the handshake of Gnutella as well. The wiki shows it as `GIV 0:`, the GUID in hexadecimal, a slash and two line feeds. A G2 client can read the GUID alone, but the length of the line can vary (H5).

## Example

The bytes are synthetic: they are not the output of a client. The node that wants the file is at 192.0.2.1, port 6346, an address reserved for documentation. `TO` holds the invented GUID of the node in [the example of a query hit](query-hit.md#example). [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte between the children and the payload.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/PUSH` | `5C 1B 50 55 53 48 48 10 54 4F 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 00 C0 00 02 01 CA 18` |

The [fixture](../tests/push.json) holds the same bytes with their names and payloads. `tools/check.py` builds the bytes from it and compares them with the page. Over UDP, the packet follows [the header of a datagram](udp-header.md).

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | gtk-gnutella writes `/PUSH` with `TO` as the first child, then `TLS` when it supports TLS. The payload is its own address and port: six bytes for IPv4, or 18 for IPv6. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_push`, `g2_build_add_tls`; `src/lib/gnet_host.c`, `host_ip_port_poke`. Writing. |
| W2 | GnucDNA writes `/PUSH` with `TO` as the only child. The payload is an address of six bytes. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PUSH`. Writing. |
| W3 | When Shareaza asks a node to connect to it, it writes `/PUSH` with `TO` as the only child. The payload always has 24 bytes: its IPv4 address and port, then its IPv6 address and port. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/Network.cpp`, `CNetwork::SendPush`. Writing. |

Each row says what the cited code writes at the cited commit. It does not say that a release sent such a packet or that the network carries it. The wiki page about data types gives six bytes for an IPv4 node address ([search#H14](search.md#what-the-wiki-says)). It does not give the form with 18 bytes in W1 or the one with 24 bytes in W3.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/PUSH` asks a node to open a TCP connection to an address and to send the push handshake. An addressed `/PUSH` goes to a hub that can reach the leaf. A hub can send it to its own leaf without an address. | History. PUSH, revision 85150, sections */PUSH*, *Sending* and *Receiving*. |
| H2 | The payload is the network address of the node to contact, with its port. `/PUSH/TLS` says that the sending host can accept TLS connections. | History. PUSH, revision 85150, sections *Payload* and */PUSH/TLS*. |
| H3 | Any packet can be addressed to a node by its GUID, with a first child named `TO` that holds the 16 bytes. A receiver forwards the packet to the destination or toward it, and does not interpret it unless the GUID is its own. A packet from a leaf over TCP can go anywhere, a packet from a hub only to a leaf, and a packet that came over UDP not over UDP. Some packet types have rules of their own. A leaf that cannot accept traffic is reached through one of its hubs, or a hub in the same cluster. | History. ROUTE, revision 1645, sections *Addressed Packet Forwarding* and *Reverse Connection (Push) Requests*. |
| H4 | The push handshake is `PUSH guid:` followed by the GUID in hexadecimal, a carriage return and a line feed, then an empty line that ends the same way. The GUID is that of the node that opens the connection. The handshake shows that a push caused the connection, and states no purpose. The connection can serve for anything that a normal TCP link can. | History. ROUTE, revision 1645, section *Push Handshaking*. |
| H5 | Clients are strongly advised to support the push handshake of Gnutella too, because a node may not know which of the two networks the other node uses. The wiki shows it as `GIV 0:`, the GUID in hexadecimal, a slash and two line feeds. A G2 client can ignore the zero and the slash. The length of that handshake varies. | History. ROUTE, revision 1645, section *Push Handshaking*. |

## Related pages

[Answering a search](query-hit.md) covers the packet that gives the GUID and the hubs. [Opening a TCP connection](tcp-connection.md) covers the handshake of a G2 connection. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
