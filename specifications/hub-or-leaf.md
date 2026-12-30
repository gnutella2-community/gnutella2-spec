# Being a hub or a leaf

A node of Gnutella2 is a hub or a leaf. This page covers which nodes should be hubs, what a hub has to do, how many connections each role keeps, and how a node changes its role. The rules come from the wiki (H1 to H7). Five inspected clients show the numbers and the conditions that a client uses (R1 to R7).

**Status.** Working description. The source claims come from reading five clients on 30 December 2026, each at a pinned commit. No run is recorded.

## Which role to take

The network aims at many leaves and few hubs. How many leaves there can be for each hub depends on the resources of the nodes (H1).

- **Leaf.** A node must be a leaf if one of these is true: its bandwidth, processor or memory is limited, its uptime is expected to be short or cannot be predicted, or it cannot accept TCP connections or UDP datagrams from outside (H2).
- **Hub.** A node that meets the conditions below can be a hub. It must also consider whether the network needs another one (H3, H4).

The wiki gives these conditions for a hub (H3):

- An operating system that supports more than 100 sockets.
- Enough free processor time and memory.
- An uptime of many hours, and at least two. A node can also take its earlier uptimes into account.
- Enough bandwidth, above all for what it receives.
- It accepts TCP connections and UDP datagrams from outside.

No node knows for certain whether the network needs another hub. A node can estimate it from the state of the nodes near it, above all of the hubs in its hub cluster (H4). In the wiki, a hub states in `/LNI/HS` how many leaves it has and how many it accepts at most ([neighbour-information#H3](neighbour-information.md#what-the-wiki-says)).

gtk-gnutella has only the role of a leaf on Gnutella2 (R6).

## What a hub has to do

A leaf has no special duties (H2). A hub has these tasks (H6):

| Task | Where this reference describes it |
|---|---|
| Know the hubs of its cluster and their neighbours, and keep its own neighbours up to date | [Keeping neighbours informed](neighbour-information.md) |
| Keep a table of the shortest routes to nodes | [Routes to a node or a search](routing.md) |
| Keep the query hash table of each connection, to choose where a search goes | [Telling a hub what a node shares](query-hash-tables.md) |
| Give its neighbouring hubs one table that covers its own files and the tables of its leaves, without those of other hubs | [Telling a hub what a node shares](query-hash-tables.md) |
| Watch its connections, and decide whether to become a leaf again | [Changing the role](#changing-the-role) |
| Keep discovery services such as GWebCaches up to date | [Finding hubs through a GWebCache](gwebcache.md) covers the request for hubs only |

A hub also makes its own address known to distant hubs: see [advertising a hub](hub-advertisement.md).

A hub and its neighbouring hubs form a hub cluster. The cluster is the smallest part of the network that a search can address (H7): see [searching through hubs](search.md).

## How many connections

| Connections | The wiki (H5) | Shareaza (R2) | GnucDNA (R4) | Quazaa (R5) | gtk-gnutella (R6) | g2cd (R7) |
|---|---|---|---|---|---|---|
| Of a leaf, to hubs | 2 | 2 | 2 | 3 | Up to 2 | |
| Of a hub, to hubs | 5 to 30 | 6 | 6 to 9 | 6 | | Up to 4 |
| Of a hub, to leaves | 200 to 300 | Up to 300 | Up to 5, 100, 150 or 200 | Up to 300 | | Up to 150, with those to hubs |

The numbers of the wiki date from 2005, and describe what is typical. It adds that the number of connections between hubs must grow with the network (H5). The numbers of the clients are defaults in their source. *Up to* marks a limit. For the other numbers of the clients, the cited code also tries to reach them. An empty cell means that the page has no number for that role.

## Changing the role

A node states its role in the headers that open a TCP connection ([tcp-connection#H4](tcp-connection.md#what-the-wiki-says)). There, a hub can also ask the other node to become a hub if it can. NODES says that a hub decides whether to become a leaf, and gives no steps for it (H6).

GnucDNA and Quazaa close all their Gnutella2 connections when they change their role (R3, R5). Each new connection then opens with headers that can state the new role. This last step is inferred from R3, R5 and tcp-connection#H4.

These conditions come from the source of two inspected clients:

- **From leaf to hub.** GnucDNA becomes a hub after 15 minutes without a connection to a hub (R3). Quazaa does so after 11 minutes, when its role is not set by hand (R5).
- **From hub to leaf.** About once a minute, GnucDNA checks whether it has a connection to another hub and fewer than 70% of the leaves that it can accept. When this is true at more than 40 checks in a row, it becomes a leaf, unless it is set to stay a hub (R3).

## What five clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | Shareaza has a setting for its role: automatic, leaf or hub. With the automatic one, its conditions for a hub include 250 MB of physical memory, a speed of 200 Kb/s in each direction in its settings, that it is not firewalled for UDP, and that its network has been stable for three hours, or for two when the setting `HubVerified` is on. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/NeighboursWithConnect.cpp`, `CNeighboursWithConnect::IsG2HubCapable`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |
| R2 | By default, Shareaza tries to keep 2 connections to hubs as a leaf. As a hub, it tries to keep 6 to other hubs, and accepts up to 300 leaves. At the first start and in its setup wizard, it sets the number of leaves by the download speed in its settings, from 50 to 500. The default speed gives 300. A build for local networks has other defaults. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/Settings.cpp`, `CSettings::Load`, `CSettings::OnChangeConnectionSpeed`; `shareaza/WizardConnectionPage.cpp`, `CWizardConnectionPage::OnWizardNext`; `shareaza/NeighboursWithConnect.cpp`, `CNeighboursWithConnect::Maintain`. Reading. |
| R3 | GnucDNA becomes a hub when it is a leaf and has had no connection to a hub for 900 seconds. As a hub, it checks about once a minute whether it has a connection to another hub and fewer than 70% of the leaves that it can accept. When this is true at more than 40 checks in a row, it becomes a leaf, unless it is set to stay a hub. It removes its Gnutella2 connections when it changes its role. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Control.cpp`, `CG2Control::HubBalancing`, `CG2Control::SwitchG2ClientMode`, `CG2Control::ManageNodes`; `DnaCore.cpp`, `CDnaCore::Load`. Reading. |
| R4 | By default, GnucDNA tries to keep 2 connections to hubs as a leaf, and between 6 and 9 as a hub. It accepts at most 5, 100, 150 or 200 leaves, by the speed of the processor and the memory. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuPrefs.cpp`, `CGnuPrefs::LoadDefaults`, `CGnuPrefs::CalcMaxLeaves`; `G2Control.cpp`, `CG2Control::ManageNodes`. Reading. |
| R5 | By default, Quazaa tries to keep 3 connections to hubs as a leaf. As a hub, it tries to keep 6 to other hubs, and accepts up to 300 leaves. When its role is not set by hand, it becomes a hub after 11 minutes without a connection to a hub. It closes its Gnutella2 connections when it changes its role. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/quazaasettings.cpp`, `CQuazaaSettings::loadSettings`; `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::maintain`, `CNeighboursG2::switchG2ClientMode`; `Quazaa/NetworkCore/neighboursconnections.cpp`, `CNeighboursConnections::maintain`; `Quazaa/NetworkCore/network.cpp`, `CNetwork::onSecondTimer`. Reading. |
| R6 | gtk-gnutella always acts as a leaf on Gnutella2. By default it connects to at most 2 hubs, and the setting goes up to 3. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/nodes.c`, `node_can_accept_connection`; `src/if/gnet_props.ag`, `max_g2_hubs`. Reading. |
| R7 | By default, g2cd acts as a hub. It accepts up to 150 connections in total, and up to 4 of them to hubs. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `builtin_defaults.h`, `DEFAULT_SERVER_UPEER`, `DEFAULT_CON_MAX`, `DEFAULT_HUB_MAX`; `G2MainServer.c`, `handle_config`. Reading. |

Each row says what the cited code does at the cited commit. It does not say what a release did on the network.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | There are two main types of node, hubs and leaves. The goal is as many leaves and as few hubs as possible. Limited resources set the highest ratio of leaves to hubs, which is called the *leaf density*. | History. NODES, revision 1633, section *Introduction*. |
| H2 | Leaves are the most common type and have no special responsibilities. A node with limited resources must be a leaf. This includes limited bandwidth, processor or memory, an uptime that is expected to be low or cannot be predicted, and a node that cannot accept incoming TCP or UDP. | History. NODES, revision 1633, section *Leaf Nodes*. |
| H3 | The criteria for a hub are: an operating system that supports more than 100 sockets, enough processor and memory, a long uptime of many hours and at least two, possibly with the uptimes of the past, enough bandwidth, mainly incoming, and the ability to accept incoming TCP and UDP. | History. NODES, revision 1633, section *Hub Selection Criteria*. |
| H4 | A hub must also consider whether the network needs more hubs. This cannot be known with certainty. It can be estimated from the state of nearby nodes, and of the hubs in the local cluster in particular. | History. NODES, revision 1633, section *Hub Selection Criteria*. |
| H5 | A hub keeps connections to 5 to 30 neighbouring hubs, and the number must grow with the network. It typically accepts 200 to 300 leaves, depending on its resources. In practice, a leaf connects to two hubs at the same time. | History. NODES, revision 1633, section *Hub Responsibilities*. |
| H6 | A hub keeps up-to-date information on the hubs in its cluster and their neighbours, and informs its own neighbours. It keeps a table of the shortest routes to node GUIDs. It keeps a query hash table for each connection, and one that covers its own content and the tables of its leaves, but not of hubs, for its neighbouring hubs. It watches its connections, decides whether to become a leaf, and keeps discovery services such as GWebCaches up to date. | History. NODES, revision 1633, section *Hub Responsibilities*. |
| H7 | A hub and its neighbours form a hub cluster. It is the smallest unit of the network that a search can address. | History. NODES, revision 1633, section *Hub Responsibilities*. |

## Related pages

[Opening a TCP connection](tcp-connection.md) gives the headers in which a node states its role. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page and the clients.
