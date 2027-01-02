# Finding hubs and keeping connections

A node needs the address of one hub to enter the network, and then a few connections that stay open. This page says where a node gets the addresses of hubs, which one to try first, how to tell whether a connection is still alive, and how a node can say why it closes one. The wiki and a guide for GWebCache clients give the rules for finding hubs and keeping connections. The times come from the source of five clients (R1 to R6), and the form of `/CLOSE` from that of GnucDNA (W1).

**Status.** Working description. The source claims come from reading five clients on 30 December 2026, and W1 and R7 to R9 from reading five clients on 2 January 2027, each at a pinned commit. The byte example is synthetic. No run is recorded.

## Where to get the addresses of hubs

| Source | When it is available | More |
|---|---|---|
| The known hub cache, the node's own list of hubs | Always, once the node has learned of some hubs | [What a node does with the hubs](neighbour-information.md#what-a-node-does-with-the-hubs) |
| The header `X-Try-Hubs` | While a connection opens. A hub that refuses can send it too | [tcp-connection#H5](tcp-connection.md#what-the-wiki-says), [refusing a connection](tcp-connection.md#refusing-a-connection) |
| `/KHL` from a neighbour | While a connection is open | [Other hubs: /KHL](neighbour-information.md#other-hubs-khl) |
| The children `D` and `S` of `/QA` | During a search | [The acknowledgement: /QA](search.md#the-acknowledgement-qa) |
| `/KHLA` | On request | [Asking a hub for other hubs](hub-list-request.md) |
| `/HAW`, for a hub | While it is connected to other hubs | [Advertising a hub](hub-advertisement.md) |
| A GWebCache | When the node has no other source | [Finding hubs through a GWebCache](gwebcache.md) |

A GWebCache comes last. The guide says that a client must first use its own list of hosts and the headers of the handshake, and must not send more than one request an hour ([gwebcache#H7](gwebcache.md#what-the-documents-say)). This page therefore advises a node to keep its known hub cache when it stops, so that it can start without a GWebCache the next time.

## The first connection

This reference advises a node to bind its TCP and UDP sockets first: see [When the node does not listen](neighbour-information.md#when-the-node-does-not-listen).

1. **Take a hub from the known hub cache.** The cache is sorted by the time when each hub was last seen, and hubs that were seen too long ago are removed ([neighbour-information#H8](neighbour-information.md#what-the-wiki-says)).
2. **If the cache is empty, or about 20 of its hubs have given no connection, ask a GWebCache** ([gwebcache#H10](gwebcache.md#what-the-documents-say)). [The example](gwebcache.md#example) shows a request, its answer, and what to do with each line.
3. **Open a TCP connection** to the hub, as in [the three blocks](tcp-connection.md#the-three-blocks). Give up after a time limit, and try the next hub.
4. **If the hub refuses, read its headers.** It can name other hubs to try.
5. **Go on until the node has enough connections.** In the wiki, a leaf connects to two hubs. [Being a hub or a leaf](hub-or-leaf.md#how-many-connections) gives the numbers for both roles.

The wiki gives no time limit for step 3. The inspected clients use these values:

| Client | It gives up after | The time covers | Claims |
|---|---|---|---|
| Shareaza | 16 seconds, then 45 seconds | The TCP connection, then the three blocks | R1 |
| gtk-gnutella | 90 seconds without progress | The TCP connection and the three blocks | R2 |
| GnucDNA | More than 99 seconds | The TCP connection and the three blocks | R3 |
| Quazaa | 16 seconds | The TCP connection and the three blocks | R4 |
| Sharelin | 5 seconds | The TCP connection and the three blocks | R5 |

## Keeping a connection

Both neighbours send packets even when nobody searches:

- **`/LNI` and `/KHL`.** Send `/LNI` as soon as the connection is open: Shareaza waits for one ([neighbour-information#R1](neighbour-information.md#what-two-clients-read)). In the wiki, `/LNI` then goes out again when its content has changed, and `/KHL` at regular intervals. [Keeping neighbours informed](neighbour-information.md#when-to-send-them) gives the times.
- **`/PI`.** When no packet has arrived for some time, a node can send a ping, and the other end should answer with a pong at once ([framing#P1](framing.md#what-the-wiki-says), [framing#H4](framing.md#what-the-wiki-says)).

If no pong arrives in time, the node can close the connection and look for another hub. The wiki leaves both times to the client. The inspected clients use these values:

| Client | It sends a ping | It closes a silent connection | Claims |
|---|---|---|---|
| Shareaza | After 70 seconds without a packet, at least 15 seconds after the ping before | After 140 seconds without a packet | R1 |
| gtk-gnutella | After 120 seconds without data, at least 120 seconds after the ping before | When a ping has no answer and it is time for another | R2 |
| GnucDNA | After 30 seconds without data, and then every 5 seconds | After more than 60 seconds without data | R3 |
| Quazaa | At its first check of the open connection. Then after 30 seconds without a packet, or 120 seconds after the ping before, when that one has its answer | After 60 seconds without a packet | R4 |
| Sharelin | Every 15 seconds | After 20 seconds without a packet | R5 |

These values are those of the clients, not of the protocol. *Data* in the table means any bytes, also those of an incomplete packet.

## Saying why a connection closes

The packet `/CLOSE` says why a node closes a connection. The two exports of the wiki do not describe it. Its form here is the one that GnucDNA writes (W1):

- The payload is the reason as text, without a zero byte at the end.
- The packet can have children. The payload then follows them.

The example is synthetic: it is not the output of a client. The reason is `Shutting down`.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/CLOSE` with a reason and no children | `60 0D 43 4C 4F 53 45 53 68 75 74 74 69 6E 67 20 64 6F 77 6E` |

[The structure of a packet](packet-structure.md) explains the control byte and the length. The [fixture](../tests/connections.json) holds the same bytes.

This is advice, not a rule of the wiki:

- **When you close an established G2 connection,** you can send `/CLOSE` first, with a short reason in ASCII. Do not wait for an answer.
- **When you receive a `/CLOSE`,** skip all its children. The reason is text from another node: if you show it, show only the printable characters, on one line and up to a length that you choose. Do not answer with a `/CLOSE` of your own.
- **Do not rely on it.** A connection can also close without a `/CLOSE`.

## What five clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | By default, Shareaza gives up a TCP connection that is not open after 16 seconds, and a handshake that is not complete after another 45 seconds. It closes an open connection on which no packet has arrived for 140 seconds. It sends `/PI` over TCP when no packet has arrived for half of that time, at least 15 seconds after the one before. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/Neighbour.cpp`, `CNeighbour::OnRun`; `shareaza/G2Neighbour.cpp`, `CG2Neighbour::OnRun`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |
| R2 | gtk-gnutella takes hubs from its cache of G2 hubs. It asks a GWebCache when it still needs a hub and that cache is empty. It can also ask one when the cache is not empty but it has no G2 connection. By default, it gives up a connection that has made no progress for 90 seconds before the handshake is complete. On an open G2 connection it sends `/PI` when it has received nothing for 120 seconds, at least 120 seconds after the one before. If that ping still has no answer when it is time for another, it closes the connection instead. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/hosts.c`, `host_timer`, `host_cache_allow_bypass`; `src/core/nodes.c`, `node_timer`, `node_is_now_connected`; `src/core/alive.c`, `alive_make`, `alive_send_ping`; `src/if/gnet_props.ag`, `node_connecting_timeout`. Reading. |
| R3 | GnucDNA takes hubs from its lists of G2 nodes. It asks a GWebCache, among other conditions, when these give none, it has no connection to a hub and its Gnutella part is not running. It gives up a connection when it has counted more than 99 seconds and the handshake is not complete. When it has received nothing on an open connection for 30 seconds, it sends `/PI` every 5 seconds, and it closes the connection after more than 60 seconds. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Control.cpp`, `CG2Control::TryConnect`; `G2Node.cpp`, `CG2Node::Timer`; `G2Node.h`, `G2_CONNECT_TIMEOUT`. Reading. |
| R4 | Quazaa asks a GWebCache when it has no connection to a hub, is not opening one, and its host cache has no hub that it can try. By default, it closes a connection whose handshake is not complete 16 seconds after the attempt began, and an open one on which no packet has arrived for 60 seconds. It sends `/PI` at its first check of an open connection, and then when no packet has arrived for 30 seconds or 120 seconds after the one before, unless it still waits for a pong. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::maintain`; `Quazaa/NetworkCore/neighbour.cpp`, `CNeighbour::onTimer`; `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::onTimer`; `Quazaa/quazaasettings.cpp`, `CQuazaaSettings::loadSettings`. Reading. |
| R5 | Sharelin gives up a connection after 5 seconds if the handshake is not complete. On an open connection it sends `/PI` every 15 seconds, and it closes the connection when no packet has arrived for more than 20 seconds. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/connector_impl.cpp`, `ConnectorImpl::start`, `ConnectorImpl::onTimeout`, `ConnectorImpl::onG2Connected`; `src/g2net/node_impl.cpp`, `NodeImpl::tick`, `NodeImpl::handlePacket`. Reading. |
| R6 | Sharelin takes a hub at random from its hub cache. When the cache is empty, it asks a GWebCache. It tries to open connections until it has 2 by default, with up to 10 attempts at the same time. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/connectorsmanager.cpp`, `ConnectorsManager::connect`, `ConnectorsManager::tick`; `src/settings_mgr.cpp`, `maxHubs`. Reading. |

Each row says what the cited code does at the cited commit. It does not say what a release did on the network.

## What five clients do with /CLOSE

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | GnucDNA can send `/CLOSE` before it closes an established G2 connection, with the reason as the payload. It does not send one in every case. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Node.cpp`, `CG2Node::CloseWithReason`; `G2Protocol.cpp`, `CG2Protocol::Encode_CLOSE`. Writing. |
| R7 | g2cd has the name `CLOSE` in its table of packets, and its handler ignores such a packet. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Packet.c`, `g2_packet_dict`, `empty_action_p`. Reading. |
| R8 | The names of G2 packets in gtk-gnutella and in Sharelin do not include `CLOSE`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/msg.c`, `g2_msg_symbolic_names`; SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2packet/packets.hpp`, the constants of type `PacketType`. Reading. |
| R9 | Quazaa does not handle the name `CLOSE` when it receives a packet over TCP. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::onPacket`. Reading. |

Each row says what the cited code does at the cited commit. It does not say what a release did on the network.

## Related pages

[Ping and pong](framing.md) gives the bytes of `/PI` and `/PO`. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the clients.
