# Asking a node to connect back

A node that cannot accept an incoming TCP connection may still be able to open one. On this page, [*firewalled*](../README.md#words-and-notation) means only that. The packet `/PUSH` asks such a node to connect to the address that the packet gives. This page covers the packet, how it reaches the node through a hub, and the first line that the node sends on the new connection. The formats come from the wiki (H1 to H5). Three inspected clients write the packet (W1 to W3).

**Status.** Working description. The byte example is synthetic. The source claims come from reading three clients on 29 December 2026, each at a pinned commit. No run is recorded.

## The steps

In these steps, node A wants a file from node B, and B is firewalled. A can accept connections.

1. A has a [query hit](query-hit.md) from B. It holds the GUID of B in `GU`, and the address of at least one hub of B in `NH`. It has no `G1`: with `G1`, the nodes in `NH` belong to Gnutella and should get a push of that network ([query-hit#H5](query-hit.md#what-the-wiki-says)).
2. A sends `/PUSH` to a hub of B. The packet holds the address of A, and the GUID of B in the child `TO` (H1, H2, H3).
3. The hub finds B by its GUID and forwards the packet to it over their connection (H3). [An example](routing.md#example) shows this step.
4. B opens a TCP connection to the address of A, and sends the [push handshake](#the-push-handshake) (H1, H4).
5. A uses the connection as if it had opened it, for example to [request the file](download.md) (H4).

```mermaid
%% id: reverse-connection
sequenceDiagram
  accTitle: A push, and the connection that it causes
  accDescr: Node A sends a push to a hub of node B. The hub forwards it to B over their connection. B opens a new TCP connection to A and sends the push handshake on it. A then uses the connection, for example to request a file.
  participant A as Node A (wants the file)
  participant H as Hub of B
  participant B as Node B (firewalled)
  Note over A,B: The push travels through a hub of B
  A->>H: /PUSH with the address of A, TO names B
  H->>B: The same /PUSH, over their connection
  Note over A,B: A new TCP connection, which B opens
  B-->>A: Opens a TCP connection to the address of A
  B->>A: Push handshake: PUSH guid: and the GUID of B
  Note over A,B: A uses the connection, for example for a file
  A->>B: HTTP request
  B->>A: HTTP answer
```

**Diagram.** Historical description: steps 2 to 5, as the wiki gives them ([H1](#what-the-wiki-says), [H2](#what-the-wiki-says), [H3](#what-the-wiki-says), [H4](#what-the-wiki-says)). Each step follows from the one before it. The dashed arrow opens the TCP connection: B opens it, and A then sends the request on it. The handshake does not say what the connection is for, so the last two arrows are one possible use. [Downloading a file](download.md#the-request) describes them.

A hub can also send `/PUSH` to one of its own leaves. The packet then needs no `TO`. The payload still gives the address to connect to (H1, H2).

## The packet: /PUSH

The payload is the node address to connect to (H2). [Common data types](data-types.md#node-addresses) gives its form.

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /PUSH/TO | The node that the packet is for | The GUID of the node, 16 bytes | H3 |
| /PUSH/TLS | The node that sends the packet accepts TLS connections | None. See [the TLS child](../identifiers/tls.md) | H2 |

## Forwarding an addressed packet

`TO` is not special to `/PUSH`. Any root packet can have it, and is then an addressed packet. `TO` is the first child of the packet. A node that receives a packet for another node passes it on to that node, or toward it, and does not act on it (H3). [Routes to a node or a search](routing.md#forwarding-an-addressed-packet) says where a node can forward such a packet and how it finds the way.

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
| W3 | When Shareaza asks a node to connect to it, it writes `/PUSH` with `TO` as the only child. The payload always has 24 bytes: its IPv4 address and port, then its IPv6 address and port. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/Network.cpp`, `CNetwork::SendPush`. Writing. |

Each row says what the cited code writes at the cited commit. It does not say that a release sent such a packet or that the network carries it. The wiki page about data types gives six bytes for an IPv4 node address ([data-types#H3](data-types.md#what-the-wiki-says)). It does not give the form with 18 bytes in W1 or the one with 24 bytes in W3.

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
