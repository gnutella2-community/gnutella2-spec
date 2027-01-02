# Routes to a node or a search

Some packets do not go straight to the node that they are for. A query hit can travel back to the searcher through a hub, and a request to connect back can reach a firewalled node through a hub too. The hub finds the way by a GUID. This page covers the table that a node keeps for this, how a query hit and an addressed packet use it, and how long an entry lasts. The rules come from the wiki (H1 to H5). Four inspected clients show what an entry can hold (R1 to R4).

**Status.** Working description. The example is synthetic. The source claims come from reading three clients on 30 December 2026 and a fourth on 2 January 2027, each at a pinned commit. No run is recorded.

## The route cache

A node keeps a *route cache*. Each entry leads from a GUID to the place where a packet for that GUID should go next (H1):

| The GUID names | The entry leads to |
|---|---|
| A node | The TCP connection that is the best way to that node, or a UDP address |
| A search | The easiest way back to the node that started the search, in the same form |

One cache serves both kinds, and any other exchange that has a GUID (H2). Every node must keep such a cache, and the wiki names it among the tasks of a hub (H1, H5).

## How a query hit returns to the searcher

1. A hub receives a query. The payload is the GUID of the search ([search#H3](search.md#what-the-wiki-says)). The hub notes that GUID with a way back to the searcher (H2).
2. The hub passes the query on, for example to a leaf ([search#H5](search.md#what-the-wiki-says)).
3. A `/QH2` arrives from the leaf. The last 16 bytes of its payload are the GUID of the search ([query-hit#H1](query-hit.md#what-the-wiki-says)).
4. The GUID belongs to no search of the hub itself. The hub finds the entry, raises the hop count by one and sends the packet on by the route ([query-hit#H1](query-hit.md#what-the-wiki-says)).

The way back depends on the query. Without [`/Q2/UDP`](search.md#the-query-q2), replies return over the TCP connection ([search#H4](search.md#what-the-wiki-says)). With it, a query hit can go to the return address, or back along the way that the query came ([query-hit#H1](query-hit.md#what-the-wiki-says)). The return address can be that of the searcher's own hub, which then passes the query hit on to the searcher: see [three ways to send a query](search.md#three-ways-to-send-a-query).

The wiki does not give these steps as one list. They are inferred from H1 and H2, together with the claims that each step cites. The hub can find the GUID of the search without reading the single results.

## Forwarding an addressed packet

Any root packet can be addressed to a node. Its first child is then `TO`, which holds the GUID of that node ([push#H3](push.md#what-the-wiki-says)). A node that receives such a packet compares the GUID with its own. If the packet is for another node, it does not act on the packet. It looks up the GUID in its route cache (H1), and passes the packet on to that node or toward it. The wiki limits the forwarding, so that no packet goes round in a loop ([push#H3](push.md#what-the-wiki-says), H4):

| The packet came | The node can forward it |
|---|---|
| From a leaf over TCP | Anywhere |
| From a hub | To a leaf only |
| Over UDP | Not over UDP |

With these rules, a packet can reach any node in two hops (H4). To reach a leaf that cannot accept traffic, a sender has two ways ([push#H3](push.md#what-the-wiki-says)):

- **Through a hub of the leaf.** The hub sends the packet to the leaf over their connection.
- **Through another hub of the same [hub cluster](../README.md#words-and-notation).** If this hub got the packet from a leaf over TCP, it can send it over TCP to the hub of the leaf. The hub of the leaf got it from a hub, and can still send it to a leaf. These steps are inferred from the table.

A type of packet can have rules of its own, which then take the place of these ([push#H3](push.md#what-the-wiki-says)).

## Example

This example goes on from [a first search](first-search.md), with the same three nodes. After the packet V3 of that page, suppose that the cache of the hub holds these two entries. They are inferred from H1 to H3, and from what the packets in the last column say:

| GUID | It names | The entry leads to | The hub knows it from |
|---|---|---|---|
| `10` to `1F` | The search | The connection to the searcher | The query, [first-search#V1](first-search.md#the-packets) |
| `30` to `3F` | The answering node | The connection to the answering node | Its `/LNI`, [neighbour-information#V1](neighbour-information.md#examples) |

The example shows one use of each entry:

1. **The result goes back.** The hub receives the query hit [first-search#V4](first-search.md#the-packets). Its payload ends with `10` to `1F`. The hub raises the hop count from 0 to 1 and sends the packet over the connection to the searcher. This is [first-search#V5](first-search.md#the-packets).
2. **The push goes out.** The searcher wants the file, and the answering node cannot accept TCP connections. The searcher sends the hub the packet [push#V1](push.md#example), over their TCP connection. Its child `TO` holds `30` to `3F`, so the hub sends the packet over the connection to the answering node. The packet came from a leaf over TCP, so the hub can forward it anywhere. It forwards the bytes that it received ([packet-structure#H9](packet-structure.md#what-the-wiki-says)).

The answering node finds its own GUID in `TO`. It then opens a connection to the address in the payload, as [the page about the push](push.md#the-steps) describes.

## How long an entry lasts

The wiki gives no number. It asks a node to keep a route for a suitable time, and to take into account when the route is used. The GUIDs of the connected neighbours are a special case: these entries need never expire (H3).

Two inspected clients set a limit: 3 minutes (R1) and 10 (R2). Quazaa starts the time again when it looks up the route (R2). Shareaza gives its caches a duration from a setting, 10 minutes by default (R4).

## What four clients keep

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | A route in GnucDNA has an address, a GUID and a time at which it expires. The header sets a lifetime of 180 seconds. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Control.h`, `G2_Route`, `ROUTE_EXPIRE`. Reading. |
| R2 | A route in Quazaa has a GUID, a connection, an address and a time at which it expires. By default, the time is 600 seconds after the route was added, and 600 seconds after each lookup that finds it. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/routetable.h`, `G2RouteItem`, `RouteExpire`; `Quazaa/NetworkCore/routetable.cpp`, `CRouteTable::add`, `CRouteTable::find`. Reading. |
| R3 | An entry in the GUID cache of g2cd has an address, a GUID, a time and a kind. The kinds include a neighbouring hub, a leaf, a hub named in a `/KHL` and a query. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2GUIDCache.h`, `struct guid_entry`, `enum guid_type`. Reading. |
| R4 | An entry in the route cache of Shareaza has a GUID, a neighbour or an address, and the time when it was added. Shareaza has one cache for nodes and one for searches. It gives each cache a duration from a setting, which is 10 minutes by default. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/RouteCache.h`, `CRouteCacheItem`; `shareaza/RouteCache.cpp`, `CRouteCache::SetDuration`; `shareaza/Network.h`, `CNetwork::NodeRoute`, `CNetwork::QueryRoute`; `shareaza/Network.cpp`, `CNetwork::OnRun`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |

Each row says what the cited code does at the cited commit. It does not say what a release did on the network.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | Every node must keep a route cache that maps the GUIDs of nodes to destinations. A node consults it when a packet has to go to, or toward, a node that is addressed by GUID. An entry has the GUID of the target node, and either the local TCP connection with the best route or a UDP address for the node or for the best route to it. | History. ROUTE, revision 1645, sections *Introduction* and *Data*. |
| H2 | There is one cache for all purposes. GUIDs identify nodes, searches and other requests, and each can be mapped to the easiest route back to its owner. | History. ROUTE, revision 1645, sections *Performance* and *Applications*. |
| H3 | The cache must be addressable by GUID, and must refresh its entries so that it keeps a route for a suitable time, based on how the route is used. A node should know its connected neighbours. Their GUIDs are a special case that need never expire. | History. ROUTE, revision 1645, sections *Performance* and *Applications*. |
| H4 | The limits on forwarding an addressed packet prevent loops, and allow any node to be reached in two hops. | History. ROUTE, revision 1645, section *Addressed Packet Forwarding*. |
| H5 | The tasks of a hub include a routing table that maps the GUIDs of nodes to the TCP connections and UDP addresses with the shortest route. | History. NODES, revision 1633, section *Hub Responsibilities*. |

## Related pages

[Answering a search](query-hit.md) and [asking a node to connect back](push.md) describe the two packets of the example. [Keeping neighbours informed](neighbour-information.md) covers `/LNI`, which gives the GUID of a neighbour. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
