# Keeping neighbours informed

Two nodes that have [opened a TCP connection](tcp-connection.md) tell each other about themselves and about the hubs that they know. Each is then a neighbour of the other. They use two packets. `/LNI`, the *local node information*, describes the node that sends it. `/KHL`, the *known hub list*, names other hubs. A node also sends its hubs a [query hash table](query-hash-tables.md). Until a leaf has done so, three inspected clients pass it no search of another node ([query-hash-tables#R1 to R3](query-hash-tables.md#how-the-inspected-clients-use-a-table)).

The formats come from the wiki (H1 to H8). Five inspected clients write `/LNI` (W1 to W5), and three of them write `/KHL` (W1, W3, W4). Two show what a client does with the packets (R1 to R3).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading four clients on 29 December 2026, and five on 31 December 2026 for W5 to W10, each at a pinned commit. No run is recorded.

## When to send them

| Packet | On a new connection | Later |
|---|---|---|
| `/LNI` | At once | At regular intervals if its content has changed. At least one minute between two packets is recommended (H1) |
| `/KHL` | The wiki does not say. Shareaza normally sends one at the first check of its timer, soon after the connection opens, and GnucDNA after about a minute (W1, W3) | At regular intervals, even if nothing has changed. One minute is suggested on busy links, and a leaf can send to its hubs less often (H5) |

`/KHL` repeats even without changes, so that the times in the neighbour's lists stay fresh (H5). Both packets go to hubs and to leaves (H1, H5).

Send `/LNI`, with its children, as soon as the connection is open. Shareaza closes the connection when it receives none with the compound flag in time (R1).

## The sender itself: /LNI

`/LNI` has no payload. The wiki lists the children below. [Common data types](data-types.md) gives the forms of a node address, a GUID and an integer.

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /LNI/NA | The address of the node | A node address | H2 |
| /LNI/GU | The GUID of the node | 16 bytes | H2 |
| /LNI/V | The software of the node | A [vendor code](../identifiers/vendors.md) of four bytes | H2 |
| /LNI/LS | The files that the node shares | Two integers of 32 bits: the number of files, then their size in KB | H3 |
| /LNI/HS | The leaves of the node | Two integers of 16 bits: the number of leaves, then the maximum | H3 |
| /LNI/FW | The node is firewalled | None in the inspected writers | H4, W1, W2, W3 |
| /LNI/QK | The name in the wiki is *Query Key Caching* | None in the inspected writers | H4, W1, W4 |
| /LNI/HA | The node can become a hub | None in the inspected writer | H4, W3 |
| /LNI/RTR | The name in the wiki is *Router* | None in the inspected writer | H4, W3 |
| /LNI/UP | [The uptime of the node](../identifiers/node-uptime.md) | An integer of variable length, in seconds | H2 |
| /LNI/TLS | [The node supports TLS](../identifiers/tls.md) | None | H2 |

- `NA` and `GU` are required. `V` and `LS` are optional. Any node can send `UP`, and any node that supports TLS can send `TLS` (H2, H3).
- Only a hub should send `HS`, and a node should ignore it when it comes from a leaf (H3). GnucDNA's writer adds it in either role (W3).
- A hub adds the files of its leaves to its own in `LS` (H3). Shareaza leaves out those of the node that receives the packet (W1), and GnucDNA gives its own files alone (W3).
- `LS` and `HS` can grow in the future (H3). Shareaza takes the first values of a longer payload in both, and gtk-gnutella in `LS` (R2).
- The wiki lists `FW`, `QK`, `HA` and `RTR` and does not describe them (H4).

The node that receives the packet stores the information for later use (H1).

### When the node does not listen

A node listens when its TCP socket is bound and accepts connections. It may not listen because its user chose so, or because it cannot bind its port. The wiki requires `NA` from every sender (H2), and does not say what such a node writes there.

**Bind first.** This reference advises a node to bind its TCP and UDP sockets before it looks for hubs, and to try again when it cannot. It takes this as the canonical behaviour, because Shareaza and gtk-gnutella both wait for their sockets (W6, W7). A firewalled node does the same: it binds its sockets even if other nodes cannot reach them. The wiki says that a node should use the same port for TCP and UDP ([tcp-connection#H2](tcp-connection.md#what-the-wiki-says)). The wiki pages cited here give no such order. This is advice, not a rule of the wiki.

The clients differ in what they do while they do not listen:

- Shareaza completes no G2 connection and sends no `/LNI` until it has bound its sockets (W6).
- gtk-gnutella looks for no hub. A connection that is already open, or that the user adds, still sends `/LNI`. Its `NA` holds a port of zero and no address. `FW` is there too, at the latest after the first retry (W7).
- GnucDNA, Quazaa and Sharelin are variants. They can connect without a listener, Sharelin only when its setting says so. Then `NA` gives a port on which the node does not listen (W8 to W10). This reference advises against that.

Which form of `NA` to write on a connection that is open anyway is an [open question](#open-questions).

## Other hubs: /KHL

`/KHL` has no payload. It has three kinds of children:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /KHL/TS | The present time at the sender | A UNIX time of 32 bits | H6 |
| /KHL/NH | A hub that the sender is connected to | A node address | H6 |
| /KHL/CH | A hub from the sender's cache | A node address, then the time when the hub was last seen, in 32 bits | H6 |

- **`NH`.** Send one for each neighbouring hub. You can leave out the hub that receives the packet (H6).
- **`CH`.** Send any number, as space allows. Choose hubs that were seen recently and are not in the local cluster. They should also be previously unknown, and the wiki does not say to which node (H6). The local cluster is here the hubs in the hub cluster cache: those that are one or two hops away (H7).
- **Reading a `CH`.** The time is the last four bytes of the payload, and the address is what comes before them. An address can have another length than the six bytes of the IPv4 form (H6): [names inside a /KHL](../identifiers/khl.md) gives the longer form that Quazaa writes.
- **Times.** `TS` is optional but recommended. With it, the receiver corrects the times in `CH` when the two clocks differ (H6). [Asking a hub for other hubs](hub-list-request.md#times) gives the steps.

`NH` and `CH` can have children of their own, with the GUID, the software, the files and the leaves of the hub. [Names inside a /KHL](../identifiers/khl.md) lists them, with what three clients write.

## What a node does with the hubs

A node keeps two lists of hubs, and puts what it learns from `/KHL` in them:

| List | What it holds | What it is for | From |
|---|---|---|---|
| The hub cluster cache | Every hub that is one or two hops away | A hub takes from it the hubs that it names when it [acknowledges a search](search.md#the-acknowledgement-qa): its neighbours, and some of the hubs beyond them. A leaf can keep the list for information | `NH`, and `/LNI` |
| The known hub cache | A selection of known hubs, sorted by the time when each was last seen | Finding hubs to connect to, and hubs to [search](search.md) | `CH` |

These lists are described in H7 and H8, and what goes in each in H5. For each hub in the known hub cache, the wiki suggests storing the address and the time when it was last seen. It also suggests storing the GUID, the vendor code, the query key, and the times of the last request for a key and of the last query. A node removes hubs that were seen too long ago, and never sends them to other nodes (H8).

## Examples

The bytes are synthetic: they are not the output of a client. The addresses are reserved for documentation, and every port is 6346. The integers are little-endian.

- **The `/LNI`** comes from the leaf in [the example of a query hit](query-hit.md#example). It is at 192.0.2.7, shares one file, which it counts as 1 KB, and is firewalled.
- **The `/KHL`** comes from a hub. It gives the time 2026-01-01 00:00:00 UTC. It names a neighbouring hub at 203.0.113.9, which has 120 leaves of at most 300, and a hub from its cache at 203.0.113.3, which was seen five minutes before.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/LNI` | `54 2D 4C 4E 49 48 06 4E 41 C0 00 02 07 CA 18 48 10 47 55 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 48 08 4C 53 01 00 00 00 01 00 00 00 08 46 57` |
| V2 | `/KHL` | `54 29 4B 48 4C 48 04 54 53 00 B9 55 69 4C 0F 4E 48 48 04 48 53 78 00 2C 01 00 CB 00 71 09 CA 18 48 0A 43 48 CB 00 71 03 CA 18 D4 B7 55 69` |

[The structure of a packet](packet-structure.md) explains the control byte and the length. The [fixture](../tests/neighbour-information.json) holds the same bytes with their names and payloads. `tools/check.py` builds the bytes from it and compares them with the page.

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | Shareaza writes `NA`, `GU`, `V` and `LS`, and `FW` when it is firewalled. `LS` adds the files of its connected leaves, without the node that receives the packet. When it is not a leaf, it adds `HS` and `QK`. It sends `/LNI` on a new connection. Its timer sends `/KHL`, and takes the time of the one before as zero at the start. With default settings, it sends `/LNI` every minute, and `/KHL` every minute, or every three minutes when it is a leaf. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CG2Neighbour`, `CG2Neighbour::CreateLNIPacket`, `CG2Neighbour::SendStartups`, `CG2Neighbour::OnRun`, `CG2Neighbour::SendKHL`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | gtk-gnutella writes `LS`, `UP`, `V`, `GU` and `NA`, `FW` when it is firewalled for TCP or for UDP, and `TLS` when it supports it. It sends `/LNI` on a new connection, and again when its query hash table changes, and when it finds that it is, or is no longer, firewalled for TCP. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_lni`, `g2_build_add_firewalled`; `src/core/nodes.c`, `node_is_now_connected`, `node_qrt_changed`, `node_became_firewalled`, `node_proxy_cancel_all`. Writing. |
| W3 | GnucDNA writes `NA`, `GU`, `V`, `LS`, `HS` and `UP`. `LS` has its own files alone. It adds `HA` when its settings let it become a hub, `FW` when it is firewalled for TCP or does not have full UDP, and `RTR` when it is behind a router. It adds `NBW`, `CM` and `GPS`, which the wiki page *LNI* does not list, with 8, 4 and 4 bytes. It sends `/LNI` on a new connection, when it loads its shared files, when it has finished hashing new or changed files and, as a hub, when a leaf connects, but at least about a minute after the one before. It sends the first `/KHL` after about a minute, and then one about every minute as a hub or every five minutes as a leaf. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_LNI`; `G2Node.cpp`, `CG2Node::CG2Node`, `CG2Node::SetConnected`, `CG2Node::Timer`; `G2Control.cpp`, `CG2Control::GetLocalNodeInfo`, `CG2Control::Send_LNI`, `CG2Control::ShareUpdate`; `GnuShare.cpp`, `CGnuShare::LoadFiles`, `CGnuShare::HitTableRefresh`; `GnuFileHash.cpp`, `CGnuFileHash::Timer`; `G2Node.h`, `LNI_TIMEOUT`, `KHL_TIMEOUT_HUB`, `KHL_TIMEOUT_CHILD`. Writing. |
| W4 | Quazaa writes `NA`, `GU` and `V`, and as a hub `HS` and `QK`. It adds `g2core`, which the wiki page *LNI* does not list, with no payload. It sends `/LNI` on a new connection, and again when the total number of its G2 hubs and leaves has changed. With default settings, these later packets are at least about a minute apart, and it sends `/KHL` about every minute. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendLNI`, `CG2Node::sendStartups`; `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::maintain`, `CNeighboursG2::dispatchKHL`; `Quazaa/NetworkCore/network.cpp`, `CNetwork::setupThread`, `CNetwork::onSecondTimer`; `Quazaa/quazaasettings.cpp`, `KHLPeriod`, `LNIMinimumUpdate`. Writing. |
| W5 | Sharelin writes `NA`, `GU` and `V`, about once a minute. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2tools.cpp`, `composeLni`; `src/g2net/node_impl.cpp`, `NodeImpl::NodeImpl`, `NodeImpl::tick`. Writing. |

### Without a listener

Each row says what `NA` holds when the client does not listen, or that the client does not reach that state.

| ID | Claim | Kind and evidence |
|---|---|---|
| W6 | Shareaza runs its G2 connections, and so sends `/LNI`, only after it has bound its TCP and its UDP socket for IPv4. Until then it tries again. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/Network.cpp`, `CNetwork::OnRun`; `shareaza/Handshakes.cpp`, `CHandshakes::Listen`; `shareaza/Datagrams.cpp`, `CDatagrams::Listen`. Writing. |
| W7 | gtk-gnutella does not listen when its port is set to 0, or while it cannot bind its port. It then opens no UDP socket either, and looks for no G2 hub. A G2 connection that is already open, or that the user adds by hand, still sends `/LNI`. In that state `NA` has two bytes, a port of zero with no address before it. `FW` is present, at the latest after the first retry of its slow timer. If the program starts in that state, it uses the value saved in its last run until then. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/settings.c`, `listen_port_changed`, `request_new_sockets`, `settings_create_listening_sockets`, `listen_addr_primary`; `src/core/sockets.h`, `socket_listen_port`; `src/core/inet.c`, `inet_firewalled`; `src/if/gnet_props.ag`, `is_firewalled`, `is_udp_firewalled`; `src/main.c`, `slow_main_timer`; `src/core/nodes.c`, `node_g2_active`, `node_g2_hubs_missing`, `node_add_internal`, `node_is_now_connected`, `node_became_firewalled`; `src/core/hosts.c`, `host_timer`; `src/shell/node.c`, `shell_exec_node_add`; `src/core/g2/build.c`, `g2_build_lni`, `g2_build_add_listening_address`, `g2_build_add_host`, `g2_build_add_firewalled`; `src/lib/host_addr.c`, `packed_host_addr_size_ptr`. Writing. |
| W8 | GnucDNA makes three attempts to listen, and still connects to hubs if all fail. `NA` then holds its address and the port that it held before the attempts. `FW` is present until the program has found, in the same run, that it is not firewalled for TCP and that it has full UDP. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuNetworks.cpp`, `CGnuNetworks::CGnuNetworks`, `CGnuNetworks::Connect_G2`, `CGnuNetworks::StartListening`; `G2Control.cpp`, `CG2Control::TryConnect`, `CG2Control::Send_LNI`, `CG2Control::GetLocalNodeInfo`; `G2Protocol.cpp`, `CG2Protocol::Encode_LNI`. Writing. |
| W9 | Quazaa still connects to hubs if it cannot listen for TCP on its port. `NA` then holds the address that it has for itself, and the port that its settings gave when the network started. It writes no `FW`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/handshakes.cpp`, `CHandshakes::setupThread`; `Quazaa/NetworkCore/network.cpp`, `CNetwork::start`; `Quazaa/NetworkCore/neighboursconnections.cpp`, `CNeighboursConnections::maintain`; `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendStartups`, `CG2Node::sendLNI`. Writing. |
| W10 | Sharelin has a setting `firewalled`. When it is `yes`, the program opens no TCP listener, does not bind its UDP socket, and still connects to hubs. `NA` then holds its address, or zeros while it does not know it, and the port in its settings. It writes no `FW`. With another value, the program stops if it cannot bind a socket. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/application.cpp`, `Application::init`, `Application::run`; `src/gate_mgr.cpp`, `GateMgr::start`; `src/g2net/transceiver.cpp`, `Transceiver::Start`; `src/g2net/manager.cpp`, `Manager::start`, `Manager::tick`, `Manager::onSelf`; `src/g2net/connectorsmanager.cpp`, `ConnectorsManager::tick`; `src/common/ip.hpp`, `Address::Address`; `src/g2tools.cpp`, `composeLni`. Writing. |

## What two clients read

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | Shareaza closes a G2 connection if it has received no `/LNI` with the compound flag, the flag of a packet with children, when three times its own interval for `/LNI` has passed since the connection opened. With default settings this is three minutes. One is enough. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::OnRun`, `CG2Neighbour::OnLNI`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |
| R2 | Shareaza reads `NA`, `GU`, `V`, `LS`, `HS`, `FW` and `QK` from `/LNI`. It takes the first values of a longer `LS` or `HS`. gtk-gnutella reads `GU`, `NA`, `LS`, `V` and `UP`: the six-byte form of `NA`, the first values of a longer `LS`, and an `UP` of at most four bytes. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::OnLNI`; GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/node.c`, `g2_node_handle_lni`, `g2_node_parse_address`. Reading. |
| R3 | gtk-gnutella takes IPv4 addresses from `/KHL`: those in an `NH` of six bytes and in a `CH` of ten. It checks them, and adds the first kind to its cache of G2 hubs and the second to the hubs that it can search. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/node.c`, `g2_node_handle_khl`, `g2_node_extract_nh`, `g2_node_extract_ch`, `g2_node_parse_address`. Reading. |

Each row in the three tables says what the cited code does at the cited commit. It does not say that a release did so or that the network carries the packet.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/LNI` should be sent to a TCP neighbour upon connection, and at regular intervals after that if its information has changed. A minimum of one minute between updates is recommended. The receiver should store the information. The packet has no payload. | History. LNI, revision 85146, sections *Sending*, *Receiving* and *Payload*. |
| H2 | `/LNI/NA` holds the node address and `/LNI/GU` the GUID of the sender. Both are required. `/LNI/V` holds a vendor code of four bytes and is optional. `/LNI/UP` holds the uptime in seconds, in as many bytes as the number needs. `/LNI/TLS` has no payload, and says that the node can open and accept TLS connections. Any node can send these two. | History. LNI, revision 85146, sections */LNI/NA*, */LNI/GU*, */LNI/V*, */LNI/UP* and */LNI/TLS*. |
| H3 | `/LNI/LS` holds two 32-bit integers, for the files in the library and their KB. A hub includes what it knows of its leaves. `/LNI/HS` holds two 16-bit integers, for the leaves and their maximum. Only hubs should send it, and it should be ignored from a leaf. Both are optional or conditional, and both payloads may grow. | History. LNI, revision 85146, sections */LNI/LS* and */LNI/HS*. |
| H4 | The list of children has `/LNI/FW` (*Firewalled*), `/LNI/QK` (*Query Key Caching*), `/LNI/HA` (*Hub Able*) and `/LNI/RTR` (*Router*). The page has no section about them. | History. LNI, revision 85146, section *Children*. |
| H5 | `/KHL` is exchanged regularly over all TCP connections. One minute is suggested for busy links, and leaves may send to hubs less often. It must be sent even if nothing changes, to refresh the times. The receiver must keep neighbouring hubs in its records of the cluster, and should merge cached hubs with its own cache. The packet has no payload. | History. KHL, revision 2895, sections */KHL*, *Sending*, *Receiving* and *Payload*. |
| H6 | `/KHL/TS` holds the UNIX time at the sender, and is optional but recommended. The receiver can use it to adjust the other times in the packet. There should be one `/KHL/NH` for each neighbouring hub, possibly without the one that receives the packet. `/KHL/CH` holds a node address and, in its last four bytes, the time when the hub was last seen: a node address has a variable length. Any number can be sent, as space allows. They should be recently seen hubs that were not known before, and not hubs of the local cluster. | History. KHL, revision 2895, sections */KHL/TS*, */KHL/NH* and */KHL/CH*. |
| H7 | The hub cluster cache lists every hub that is one or two hops away. It matters mainly to a hub, which uses it to make a `/QA` with its neighbouring hubs and a selection of the hubs beyond them. A leaf can maintain it for information. It is updated from `/LNI` and `/KHL`. | History. HUBCACHE, revision 1644, section *The Hub Cluster Cache*. |
| H8 | The known hub cache gives hubs for connections and for searches, and is sorted by the time when each hub was last seen. It does not hold every hub. Its suggested content is the node address, the last seen time, the query key, the GUID, vendor information, and times that limit requests and queries. Hubs seen too long ago should be removed and never sent to other nodes. | History. HUBCACHE, revision 1644, sections *Introduction* and *The Known Hub Cache*. |

## Open questions

- What does a node write in `NA` when a G2 connection is open while it does not listen? The wiki requires `NA` (H2), and its node address starts with an address and has a port ([data-types#H3](data-types.md#what-the-wiki-says)). The pages *LNI* and *Datatypes* give no exception, and no meaning to a port of zero. Of the five clients read for W6 to W10, only gtk-gnutella then writes a form without an address (W7).

## Related pages

[Telling a hub what a node shares](query-hash-tables.md) covers `/QHT`, which a node also sends to its hubs. [Asking a hub for other hubs](hub-list-request.md) covers a similar list over UDP. [Advertising a hub](hub-advertisement.md) covers `/HAW`, which carries the address of one hub further. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
