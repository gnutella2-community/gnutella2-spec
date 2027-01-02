# Opening a TCP connection

This page covers how two Gnutella2 nodes open a TCP connection: the three blocks of headers that they exchange, how they agree on the protocol, their roles and compression, and how a node refuses. The steps come from the wiki (H1 to H8). The headers of six clients come from their source (W1 to W11).

**Status.** Working description. The source claims come from reading six clients at pinned commits on 29 and 30 December 2026. No run is recorded here.

## The three blocks

The node that opens the connection is the initiator, and the other is the receiver. The initiator can be a leaf or a hub, and it seeks a hub (H8). They exchange three blocks of text (H1):

1. The initiator sends the first block. It starts with the line `GNUTELLA CONNECT/0.6`.
2. The receiver answers with the second block. It starts with the line `GNUTELLA/0.6 200 OK`.
3. The initiator accepts with the third block. It starts with the same line as the second.

Headers follow the first line, one on each line, as a name, a colon and a value. The inspected writers end each line with a carriage return and a line feed (`0D 0A`), and end the block with an empty line. The last header is therefore followed by `0D 0A 0D 0A`. After the third block, both nodes send packets in the protocol and with the compression that they agreed on (H7).

```mermaid
%% id: three-blocks
sequenceDiagram
  accTitle: The three blocks of headers that open a Gnutella2 connection
  accDescr: The initiator opens a TCP connection and sends the first block, which offers Gnutella2. The receiver answers with the second block, which confirms it and offers it in turn. The initiator accepts with the third block. Each block states the role of its sender. The first two can offer to receive compressed data, and the last two can announce that the sender will compress, if the other node has offered it. Then both nodes send packets.
  participant I as Initiator
  participant R as Receiver
  I-->>R: Opens a TCP connection
  I->>R: Block 1: GNUTELLA CONNECT/0.6
  Note over I,R: Offers Gnutella2, and states its role<br>Can offer to receive compressed data
  R->>I: Block 2: GNUTELLA/0.6 200 OK
  Note over I,R: Confirms and offers Gnutella2, and states its role<br>Can offer to receive compressed data<br>Can announce that it compresses, if block 1 offers it
  I->>R: Block 3: GNUTELLA/0.6 200 OK
  Note over I,R: Confirms Gnutella2, and states its role<br>Can announce that it compresses, if block 2 offers it
  Note over I,R: The Gnutella2 connection is open
  I->>R: Packets
  R->>I: Packets
```

**Diagram.** Historical description: what the wiki says of a handshake that succeeds ([H1](#what-the-wiki-says), [H3](#what-the-wiki-says), [H4](#what-the-wiki-says), [H6](#what-the-wiki-says), [H7](#what-the-wiki-says)). The three blocks follow one another in this order. The order of the two last arrows has no meaning. A node compresses only if the other one has offered to receive compressed data: see [the stream](compression.md#the-stream). Block 2 or block 3 can [refuse the connection](#refusing-a-connection) instead. [The headers](#the-headers) gives the name of the header for each of these statements.

The next example shows a leaf that connects to a hub. It is synthetic: the names and versions are invented, and the addresses are reserved for documentation. The leaf listens at 192.0.2.1 and the hub at 198.51.100.2. The empty line that ends each block is not shown.

The leaf sends:

```text
GNUTELLA CONNECT/0.6
Listen-IP: 192.0.2.1:6346
Remote-IP: 198.51.100.2
User-Agent: ExampleLeaf 1.0
Accept: application/x-gnutella2
Accept-Encoding: deflate
X-Hub: False
X-Hub-Needed: True
```

The hub answers:

```text
GNUTELLA/0.6 200 OK
Listen-IP: 198.51.100.2:6346
Remote-IP: 192.0.2.1
User-Agent: ExampleHub 1.0
Accept: application/x-gnutella2
Content-Type: application/x-gnutella2
Accept-Encoding: deflate
Content-Encoding: deflate
X-Hub: True
X-Hub-Needed: False
```

The leaf accepts:

```text
GNUTELLA/0.6 200 OK
Content-Type: application/x-gnutella2
X-Hub: False
```

The leaf sends no `Content-Encoding`, so only the hub compresses what it sends (H6). [Compressing a TCP connection](compression.md) describes the compressed bytes.

## The headers

| Header | Blocks | What it says | Claims |
|---|---|---|---|
| `Accept` | 1, 2 | The protocols that the sender can receive | H3 |
| `Content-Type` | 2, 3 | The protocol that the sender will send | H3 |
| `X-Hub` | 1, 2, 3 | `True` if the sender acts as a hub, `False` if it acts as a leaf | H4 |
| `X-Hub-Needed` | 1, 2 | Whether the sender wants the other node to be a hub | H4 |
| `User-Agent` | 1, 2 | The name of the sender's software, often with a version | H2 |
| `Listen-IP` | 1, 2 | The address and port where the sender listens | H2 |
| `Remote-IP` | 1, 2 | The address at which the sender sees the other node. Shareaza adds a port to an IPv4 address (W1) | H2 |
| `Accept-Encoding` | 1, 2 | `deflate` if the sender can receive compressed data | H6 |
| `Content-Encoding` | 2, 3 | `deflate` if the sender will compress what it sends | H6 |
| `X-Try-Hubs` | Not stated | Addresses of other hubs, each with the time when it was last seen | H5 |

The blocks are those that the wiki gives for the header. The inspected clients also write other headers, and some write a header in another block.

## Agreeing on the protocol

Both directions of the connection must use `application/x-gnutella2`. The initiator offers it in `Accept`. The receiver confirms with `Content-Type` and offers it in its own `Accept`. The initiator confirms with `Content-Type`. A receiver must not choose Gnutella2 if the initiator did not offer it (H3).

## Agreeing on the roles

Each node declares its role as [hub or leaf](../README.md#words-and-notation) in `X-Hub`, and says in `X-Hub-Needed` what it wants the other node to be. [Being a hub or a leaf](hub-or-leaf.md) says which role to take. The values are `True` and `False`, in upper or lower case (H4):

- A hub that sends `X-Hub-Needed: False` accepts the other node only as a leaf.
- A hub that sends `X-Hub-Needed: True` asks the other node to become a hub if it can.
- A leaf that sends `X-Hub-Needed: True` seeks a hub.

If the nodes cannot agree on their roles, one of them refuses the connection, in the third block at the latest (H4).

The inspected clients do not all write those names. Some write `X-Ultrapeer` and `X-Ultrapeer-Needed`. The wiki attributes these names to older nodes and asks new software to understand them (H4).

| Client | Role headers that it writes | Claims |
|---|---|---|
| Shareaza | `X-Ultrapeer`, `X-Ultrapeer-Needed` | W1 |
| gtk-gnutella | `X-Hub`, `X-Hub-Needed` | W3, W4 |
| Quazaa | `X-Ultrapeer` and `X-Hub`, with the same value | W5, W6 |
| GnucDNA | `X-Ultrapeer` | W7, W8 |
| Sharelin | `X-Hub`, `X-Hub-Needed` | W9, W10 |
| g2cd | `X-Ultrapeer`, `X-Ultrapeer-Needed` | W11 |

A reader that knows both names of the role header can read the role from every writer in this table. The two inspected readers know both, and prefer different ones (R1, R2).

## Refusing a connection

Either node can refuse. The first line of the second or the third block then holds an error code, as in `GNUTELLA/0.6 503 Too many connections`. Software reads the code only: the text after it is for people (H1). A refusal can still carry headers. For example, Quazaa and g2cd can list other hubs in `X-Try-Hubs` (W6, W11), and GnucDNA in `X-Try-Ultrapeers` (W8).

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | In the first block, Shareaza writes `User-Agent`, `Accept`, `X-Ultrapeer`, `X-Ultrapeer-Needed` and `Remote-IP`, which over IPv4 gives an address with a port. It adds `Listen-IP` when it listens on a port, and `Accept-Encoding` when its settings allow compression. When both networks are on and the protocol is still open, `Accept` also names the Gnutella protocol, and headers for Gnutella follow. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ShakeNeighbour.cpp`, `CShakeNeighbour::OnConnected`, `CShakeNeighbour::SendPublicHeaders`, `CShakeNeighbour::SendMinimalHeaders`, `CShakeNeighbour::SendXUltrapeerHeaders`; `shareaza/Connection.cpp`, `CConnection::SendMyAddress`. Writing. |
| W2 | When the receiver has offered and confirmed Gnutella2, Shareaza writes `Accept` and `Content-Type` in the third block, the two compression headers when they apply, and `Listen-IP` if it listens on a port and has not sent the header before. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ShakeNeighbour.cpp`, `CShakeNeighbour::SendPrivateHeaders`; `shareaza/Connection.cpp`, `CConnection::SendMyAddress`. Writing. |
| W3 | In the first block for Gnutella2, gtk-gnutella writes `Listen-IP`, `Remote-IP`, `User-Agent`, `Accept`, `X-Hub: False` and `X-Hub-Needed: True`, and `Accept-Encoding` when compression is on. It also writes `Bye-Packet` and `X-Live-Since`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/nodes.c`, `node_init_outgoing`. Writing. |
| W4 | In the third block for Gnutella2, gtk-gnutella writes `X-Hub: False` and `Content-Type`, and `Content-Encoding` when it will compress. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/nodes.c`, `node_process_handshake_header`. Writing. |
| W5 | In the first block, Quazaa writes `Accept`, `User-Agent`, `Remote-IP`, `Listen-IP`, `X-Ultrapeer` and `X-Hub`, and `Accept-Encoding` in a build with compression. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::onConnectNode`. Writing. |
| W6 | In the second and the third block, Quazaa writes `User-Agent`, `X-Ultrapeer`, `X-Hub` and `Content-Type`. The second also has `Accept`, `Remote-IP` and `Listen-IP`. A build with compression adds the compression headers when they apply. A refusal can list other hubs in `X-Try-Hubs`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::send_ConnectOK`, `CG2Node::send_ConnectError`; `Quazaa/HostCache/hostcache.cpp`, `CHostCache::getXTry`. Writing. |
| W7 | In the first block, GnucDNA writes `Listen-IP`, `Remote-IP`, `User-Agent`, `Accept` and `X-Ultrapeer`, and `Accept-Encoding` when compression is on. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Node.cpp`, `CG2Node::OnConnect`. Writing. |
| W8 | In the second block, GnucDNA writes the headers of W7, with `Accept-Encoding` in every case, and `Content-Type`, among others. In the third, it writes `X-Ultrapeer` and `Content-Type`, and `Content-Encoding` when it will compress. A refusal can list other hubs in `X-Try-Ultrapeers`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Node.cpp`, `CG2Node::Send_ConnectOK`, `CG2Node::Send_ConnectError`. Writing. |
| W9 | In the first block, Sharelin writes `Remote-IP`, `User-Agent`, `Accept`, `X-Hub: False` and `X-Hub-Needed: True`, and `Listen-IP` when it knows its address. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/connector_impl.cpp`, `ConnectorImpl::onConnected`. Writing. |
| W10 | In the third block, Sharelin writes `Content-Type` and `X-Hub: False`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/connector_impl.cpp`, `ConnectorImpl::handleReply`. Writing. |
| W11 | In the second block, g2cd writes `Content-Type`, `Accept`, `X-Ultrapeer` and `X-Ultrapeer-Needed`, among others. Its code for `X-Hub` and `X-Hub-Needed` is switched off: the file undefines `SEND_OLD_HUB_KEYS`. A refusal can list other hubs in `X-Try-Hubs`. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Acceptor.c`, `initiate_g2`. Writing. |

## What two readers do with the roles

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | When gtk-gnutella reads the second block of a Gnutella2 connection, it takes the role from `X-Hub`, or from `X-Ultrapeer` when `X-Hub` is absent. It works as a Gnutella2 leaf, and refuses when the role header is absent or says `False`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/nodes.c`, `node_process_handshake_header`. Reading. |
| R2 | Quazaa takes the role from `X-Ultrapeer`, or from `X-Hub` when `X-Ultrapeer` has no value. As the receiver, it refuses a first block without a role, without `User-Agent`, without `Remote-IP`, or whose `Accept` does not name Gnutella2. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::parseIncomingHandshake`, `CG2Node::parseOutgoingHandshake`. Reading. |

Each row says what the cited code does at the catalogued commit. It does not say that a release did the same or how often the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A handshake has three header blocks. Either of the last two can carry an error instead of the acceptance. Software interprets the error code only, and the text after it is not standardised. | History. HANDSHAKE, revision 2883, section *Handshake Stages*. |
| H2 | `User-Agent`, `Listen-IP` and `Remote-IP` should be in the first and the second block. `Listen-IP` gives the address and port where the sender listens for TCP. It should listen for UDP on the same port. `Remote-IP` gives the address from which the other node connects, so that a node behind address translation can learn its external address. | History. HANDSHAKE, revision 2883, sections *Addressing Headers* and *Identification*. |
| H3 | `Accept` and `Content-Type` negotiate the protocol as in HTTP. The type of Gnutella2 is `application/x-gnutella2`, and both directions must use it. A receiver must not accept Gnutella2 if the initiator did not offer it. If the handshake ends without Gnutella2 in both directions, the connection should be closed. | History. HANDSHAKE, revision 2883, section *Content Type (Protocol)*. |
| H4 | `X-Hub` should be in all three blocks and `X-Hub-Needed` in the first two. Their values are true or false, in upper or lower case. A hub that sends `X-Hub-Needed: False` tells the other node that it must act as a leaf. A hub that sends `X-Hub-Needed: True` asks the other node to become a hub if it can. A leaf can send `X-Hub-Needed: True` to say that it seeks a hub. `X-Ultrapeer` and `X-Ultrapeer-Needed` were in use on Gnutella2 for a long time, so software should also understand older nodes that send them. If the nodes cannot agree, the connection ends at or before the third block, with an error. | History. HANDSHAKE, revision 2883, section *Node State Negotiation*. |
| H5 | `X-Try-Hubs` holds a list, separated by commas, of addresses with a port and the time when the hub was last seen. A space separates the two, as in `192.0.2.1:6346 2007-01-10T23:59Z`. | History. HANDSHAKE, revision 2883, section *Hub Address Exchange*. |
| H6 | Support for compression is strongly recommended and not required. `Accept-Encoding: deflate` offers it, and `Content-Encoding: deflate` says that the sender will use it. Each direction can be compressed or not. The wiki advises against compression from a leaf to its hub. | History. HANDSHAKE, revision 2883, section *Compression Negotiation and Encoding*. |
| H7 | After the third block, the connection carries the negotiated protocol with the negotiated compression. | History. HANDSHAKE, revision 2883, section *Post Handshake Communication*. |
| H8 | Leaves and hubs open connections to hubs, and never to a leaf. The TCP port is not standardised, so it is stored with the address. | History. HANDSHAKE, revision 2883, section *Initiation*. |

## Related pages

[Finding hubs and keeping connections](connections.md) says where a node can get the addresses of candidate hubs, and how to keep a connection open. [The structure of a packet](packet-structure.md) describes what the connection carries after the handshake, and [keeping neighbours informed](neighbour-information.md) covers the two packets in which neighbours then describe themselves and name other hubs. [The header of a UDP datagram](udp-header.md) covers the other transport. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page and the clients.
