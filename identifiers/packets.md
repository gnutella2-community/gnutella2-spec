# Root packets and names

This page is an index. It leads from the name of a packet, or of a child inside one, to the page that describes it. A root packet is one that no other packet contains. A path starts with a slash and names a packet and the packets around it: `/QH2/H/DN` is `DN` inside `H` inside the root packet `/QH2`.

## Root packets and their pages

| Packet | What it is for | Pages |
|---|---|---|
| `/PI`, `/PO` | A ping and its answer, a pong | [Ping and pong](../specifications/framing.md) |
| `/LNI` | A node describes itself to a neighbour | [Keeping neighbours informed](../specifications/neighbour-information.md) |
| `/KHL` | A node names other hubs to a neighbour | [Keeping neighbours informed](../specifications/neighbour-information.md), [names inside a /KHL](khl.md) |
| `/HAW` | A hub makes its address known to distant hubs | [Advertising a hub](../specifications/hub-advertisement.md) |
| `/KHLR`, `/KHLA` | A request for hubs and its answer | [Asking a hub for other hubs](../specifications/hub-list-request.md) |
| `/QHT` | A node tells a hub what it shares | [Telling a hub what a node shares](../specifications/query-hash-tables.md) |
| `/Q2`, `/QA` | A query and its acknowledgement | [Searching through hubs](../specifications/search.md) |
| `/QKR`, `/QKA` | A request for a query key and its answer | [Searching through hubs](../specifications/search.md) |
| `/QH2` | The results of a search | [Answering a search](../specifications/query-hit.md) |
| `/PUSH` | A request to connect back | [Asking a node to connect back](../specifications/push.md) |
| `/UPROC`, `/UPROD` | A request for a user profile and its answer | [Asking for a user profile](../specifications/user-profile.md) |
| `/CRAWLR`, `/CRAWLA` | A crawler's request and its answer | [Mapping the network with a crawler](../specifications/crawler.md) |

## Root packets for browsing and chat

The two wiki templates do not list these names. The wiki page about browsing names `/VF` and `/PF` ([browse-host#H3](../specifications/browse-host.md#what-the-wiki-says)). The others come from the source code of clients, which the pages cite.

| Packet | What it is for | Page |
|---|---|---|
| `/VF`, `/PF` | The shared files arranged in albums and in folders | [Browsing the files of a node](../specifications/browse-host.md) |
| `/UPROAVTR` | The picture of a user | [Browsing the files of a node](../specifications/browse-host.md) |
| `/PCH` | The user takes private chats | [Browsing the files of a node](../specifications/browse-host.md) |
| `/CHATREQ`, `/CHATANS` | A request for a private chat and its answer | [Chatting with a user](../specifications/chat.md) |
| `/CMSG` | A message in a chat | [Chatting with a user](../specifications/chat.md) |

## The root packet /CLOSE

`/CLOSE` says why a node closes a connection ([Saying why a connection closes](../specifications/connections.md#saying-why-a-connection-closes)). The two wiki templates do not list it. Its form comes from the source code of GnucDNA, which that page cites.

## Wrapped Gnutella packets

Two names in the source code of Shareaza are for packets of Gnutella, the older network. `/QH1` wraps a query hit, and `/Q1` is an obsolete name for a wrapped query.

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | Shareaza names `/QH1` the wrapped query hit. A packet that wraps a Gnutella packet has no children. Its payload is the header of the Gnutella packet, 23 bytes, and then its body. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Packet.h`, `G2_PACKET_HIT_WRAP`; `shareaza/G2Packet.cpp`, `CG2Packet::New` for a Gnutella packet; `shareaza/G1Packet.h`, `GNUTELLAPACKET`. Writing. |
| R1 | Shareaza ignores a `/Q1` from a neighbour, and marks the name as obsolete. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::OnPacket`; `shareaza/G2Packet.h`, `G2_PACKET_QUERY_WRAP`. Reading. |

## Children with pages of their own

The [uptime of a node](node-uptime.md), the [TLS child](tls.md) and [vendor codes](vendors.md) occur in more than one packet and have pages of their own.

## Names inside the packets

The table holds the names in the tables of these pages, sorted by the last part of the path. The same name in two packets can mean two things.

| Path ends in | Paths |
|---|---|
| /ACCEPT | [/CHATANS/ACCEPT](../specifications/chat.md#the-packets) |
| /ACT | [/CMSG/ACT](../specifications/chat.md#the-packets) |
| /ALT | [/QH2/H/ALT](../specifications/query-hit.md#the-results) |
| /AWAY | [/CHATANS/AWAY](../specifications/chat.md#the-packets) |
| /BH | [/QH2/BH](../specifications/query-hit.md#what-the-node-offers) |
| /BODY | [/CMSG/BODY](../specifications/chat.md#the-packets), [/UPROAVTR/BODY](../specifications/browse-host.md#the-picture-of-the-user) |
| /BOGUS | [/QH2/H/BOGUS](../specifications/query-hit.md#names-that-clients-add) |
| /BUP | [/QH2/BUP](../specifications/query-hit.md#what-the-node-offers) |
| /CA | [/PO/CA](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /CACHED | [/QKA/CACHED](../specifications/search.md#the-answer-with-a-key-qka) |
| /CH | [/KHL/CH](../specifications/neighbour-information.md#other-hubs-khl), [/KHLA/CH](../specifications/hub-list-request.md#the-answer-khla), [/PO/CH](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /COLLECT | [/QH2/H/COLLECT](../specifications/query-hit.md#names-that-clients-add) |
| /COM | [/QH2/H/COM](../specifications/query-hit.md#the-results) |
| /CR | [/PI/CR](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /CSC | [/QH2/H/CSC](../specifications/query-hit.md#the-results) |
| /CT | [/QH2/H/CT](../specifications/query-hit.md#the-results) |
| /D | [/QA/D](../specifications/search.md#the-acknowledgement-qa) |
| /DENY | [/CHATANS/DENY](../specifications/chat.md#the-packets) |
| /DN | [/PF/DN](../specifications/browse-host.md#albums-and-folders), [/Q2/DN](../specifications/search.md#the-query-q2), [/QH2/H/DN](../specifications/query-hit.md#the-results) |
| /FILES | [/PF/FILES](../specifications/browse-host.md#albums-and-folders), [/VF/FILES](../specifications/browse-host.md#albums-and-folders) |
| /FR | [/QA/FR](../specifications/search.md#the-acknowledgement-qa) |
| /FW | [/LNI/FW](../specifications/neighbour-information.md#the-sender-itself-lni), [/QH2/FW](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /G | [/QH2/H/G](../specifications/query-hit.md#the-results) |
| /G1 | [/QH2/G1](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /GPS | [/CRAWLA/NH/GPS](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/NL/GPS](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/SELF/GPS](../specifications/crawler.md#the-answer-crawla) |
| /gtkgV | [/QH2/gtkgV](../specifications/query-hit.md#names-that-clients-add) |
| /GU | [/KHL/CH/GU](khl.md#names), [/KHL/NH/GU](khl.md#names), [/KHLA/CH/GU](../specifications/hub-list-request.md#the-answer-khla), [/KHLA/NH/GU](../specifications/hub-list-request.md#the-answer-khla), [/LNI/GU](../specifications/neighbour-information.md#the-sender-itself-lni), [/QH2/GU](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /H | [/QH2/H](../specifications/query-hit.md#the-results) |
| /HA | [/LNI/HA](../specifications/neighbour-information.md#the-sender-itself-lni) |
| /HG | [/QH2/HG](../specifications/query-hit.md#what-the-node-offers) |
| /HN | [/QH2/HN](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /HS | [/CRAWLA/NH/HS](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/NL/HS](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/SELF/HS](../specifications/crawler.md#the-answer-crawla), [/HAW/HS](../specifications/hub-advertisement.md#the-packet-haw), [/KHL/CH/HS](khl.md#names), [/KHL/NH/HS](khl.md#names), [/KHLA/CH/HS](../specifications/hub-list-request.md#the-answer-khla), [/KHLA/NH/HS](../specifications/hub-list-request.md#the-answer-khla), [/LNI/HS](../specifications/neighbour-information.md#the-sender-itself-lni) |
| /HUB | [/CRAWLA/SELF/HUB](../specifications/crawler.md#the-answer-crawla) |
| /I | [/Q2/I](../specifications/search.md#the-query-q2) |
| /ID | [/QH2/H/ID](../specifications/query-hit.md#the-results) |
| /IDENT | [/PI/IDENT](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /LEAF | [/CRAWLA/SELF/LEAF](../specifications/crawler.md#the-answer-crawla) |
| /LS | [/KHL/CH/LS](khl.md#names), [/KHL/NH/LS](khl.md#names), [/KHLA/CH/LS](../specifications/hub-list-request.md#the-answer-khla), [/KHLA/NH/LS](../specifications/hub-list-request.md#the-answer-khla), [/LNI/LS](../specifications/neighbour-information.md#the-sender-itself-lni) |
| /MD | [/Q2/MD](../specifications/search.md#the-query-q2), [/QH2/H/MD](../specifications/query-hit.md#the-results), [/QH2/MD](../specifications/query-hit.md#the-results), [/VF/MD](../specifications/browse-host.md#albums-and-folders) |
| /MT | [/QH2/H/PART/MT](../specifications/query-hit.md#the-results) |
| /NA | [/CRAWLA/NH/NA](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/NL/NA](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/SELF/NA](../specifications/crawler.md#the-answer-crawla), [/HAW/NA](../specifications/hub-advertisement.md#the-packet-haw), [/LNI/NA](../specifications/neighbour-information.md#the-sender-itself-lni), [/QH2/NA](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /NAME | [/CRAWLA/NH/NAME](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/NL/NAME](../specifications/crawler.md#the-answer-crawla), [/CRAWLA/SELF/NAME](../specifications/crawler.md#the-answer-crawla), [/UPROAVTR/NAME](../specifications/browse-host.md#the-picture-of-the-user) |
| /NAT | [/Q2/NAT](../specifications/search.md#the-query-q2) |
| /NH | [/CRAWLA/NH](../specifications/crawler.md#the-answer-crawla), [/KHL/NH](../specifications/neighbour-information.md#other-hubs-khl), [/KHLA/NH](../specifications/hub-list-request.md#the-answer-khla), [/QH2/NH](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /NICK | [/QH2/UPRO/NICK](../specifications/query-hit.md#what-the-node-offers) |
| /NL | [/CRAWLA/NL](../specifications/crawler.md#the-answer-crawla) |
| /P | [/QH2/H/DN/P](../specifications/query-hit.md#names-that-clients-add) |
| /PART | [/QH2/H/PART](../specifications/query-hit.md#the-results) |
| /PCH | [/QH2/PCH](../specifications/query-hit.md#what-the-node-offers) |
| /PF | [/PF/PF](../specifications/browse-host.md#albums-and-folders) |
| /PVU | [/QH2/H/PVU](../specifications/query-hit.md#the-results) |
| /QK | [/LNI/QK](../specifications/neighbour-information.md#the-sender-itself-lni), [/QKA/QK](../specifications/search.md#the-answer-with-a-key-qka) |
| /QNA | [/QKA/QNA](../specifications/search.md#the-answer-with-a-key-qka), [/QKR/QNA](../specifications/search.md#the-request-for-a-key-qkr) |
| /RA | [/QA/RA](../specifications/search.md#the-acknowledgement-qa) |
| /REF | [/QKR/REF](../specifications/search.md#the-request-for-a-key-qkr) |
| /RELAY | [/PI/RELAY](../specifications/framing.md#names-inside-a-ping-and-a-pong), [/PO/RELAY](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /REXT | [/CRAWLR/REXT](../specifications/crawler.md#the-request-crawlr) |
| /RGPS | [/CRAWLR/RGPS](../specifications/crawler.md#the-request-crawlr) |
| /RLEAF | [/CRAWLR/RLEAF](../specifications/crawler.md#the-request-crawlr) |
| /RNA | [/QKR/RNA](../specifications/search.md#the-request-for-a-key-qkr) |
| /RNAME | [/CRAWLR/RNAME](../specifications/crawler.md#the-request-crawlr) |
| /RTR | [/LNI/RTR](../specifications/neighbour-information.md#the-sender-itself-lni) |
| /S | [/QA/S](../specifications/search.md#the-acknowledgement-qa) |
| /SELF | [/CRAWLA/SELF](../specifications/crawler.md#the-answer-crawla) |
| /SNA | [/QKA/SNA](../specifications/search.md#the-answer-with-a-key-qka), [/QKR/SNA](../specifications/search.md#the-request-for-a-key-qkr) |
| /SS | [/QH2/HG/SS](../specifications/query-hit.md#what-the-node-offers) |
| /SZ | [/QH2/H/SZ](../specifications/query-hit.md#the-results) |
| /SZR | [/Q2/SZR](../specifications/search.md#the-query-q2) |
| /TFW | [/PI/TFW](../specifications/framing.md#names-inside-a-ping-and-a-pong) |
| /TLS | [/LNI/TLS](../specifications/neighbour-information.md#the-sender-itself-lni), [/PUSH/TLS](../specifications/push.md#the-packet-push), [/QH2/TLS](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /TO | [/PUSH/TO](../specifications/push.md#the-packet-push) |
| /TS | [/KHL/TS](../specifications/neighbour-information.md#other-hubs-khl), [/KHLA/TS](../specifications/hub-list-request.md#the-answer-khla), [/QA/TS](../specifications/search.md#the-acknowledgement-qa) |
| /UDP | [/PI/UDP](../specifications/framing.md#names-inside-a-ping-and-a-pong), [/Q2/UDP](../specifications/search.md#the-query-q2) |
| /UKHLID | [/KHLA/UKHLID](../specifications/hub-list-request.md#the-answer-khla) |
| /UNSTA | [/QH2/UNSTA](../specifications/query-hit.md#names-that-clients-add) |
| /UP | [/LNI/UP](../specifications/neighbour-information.md#the-sender-itself-lni), [/QH2/UP](../specifications/query-hit.md#names-that-clients-add) |
| /UPRO | [/QH2/UPRO](../specifications/query-hit.md#what-the-node-offers) |
| /URL | [/KHLA/URL](../specifications/hub-list-request.md#the-answer-khla), [/QH2/H/URL](../specifications/query-hit.md#the-results) |
| /URN | [/Q2/URN](../specifications/search.md#the-query-q2), [/QH2/H/URN](../specifications/query-hit.md#the-results) |
| /USERGUID | [/CHATANS/USERGUID](../specifications/chat.md#the-packets), [/CHATREQ/USERGUID](../specifications/chat.md#the-packets) |
| /V | [/HAW/V](../specifications/hub-advertisement.md#the-packet-haw), [/KHL/CH/V](khl.md#names), [/KHL/NH/V](khl.md#names), [/KHLA/CH/V](../specifications/hub-list-request.md#the-answer-khla), [/KHLA/NH/V](../specifications/hub-list-request.md#the-answer-khla), [/LNI/V](../specifications/neighbour-information.md#the-sender-itself-lni), [/QH2/G1/V](../specifications/query-hit.md#the-node-that-sends-the-results), [/QH2/V](../specifications/query-hit.md#the-node-that-sends-the-results) |
| /VF | [/VF/VF](../specifications/browse-host.md#albums-and-folders) |
| /XML | [/UPROD/XML](../specifications/user-profile.md#the-exchange) |
| /YOURIP | [/KHLA/YOURIP](../specifications/hub-list-request.md#the-answer-khla) |

## Names that the wiki lists

The two wiki templates list 18 root packet names. 17 of the names have a page of their own in both exports. `KHLR` is listed without a page. A row here records that the wiki lists the name. It makes no claim about client support. The source is the wiki page of the packet for `/PI` and `/PO`, and the two templates for the other names.

| Path | Page in both exports | Source |
|---|---|---|
| /CRAWLA | yes | ROOTS |
| /CRAWLR | yes | ROOTS |
| /HAW | yes | ROOTS |
| /KHL | yes | ROOTS |
| /KHLA | yes | ROOTS |
| /KHLR | absent | ROOTS |
| /LNI | yes | ROOTS |
| /PI | yes | PI |
| /PO | yes | PO |
| /PUSH | yes | ROOTS |
| /Q2 | yes | ROOTS |
| /QA | yes | ROOTS |
| /QH2 | yes | ROOTS |
| /QHT | yes | ROOTS |
| /QKA | yes | ROOTS |
| /QKR | yes | ROOTS |
| /UPROC | yes | ROOTS |
| /UPROD | yes | ROOTS |

The [source catalogue](../sources.md) identifies both templates and both exports. The names X and A in the compound example on the page about [ping and pong](../specifications/framing.md#a-compound-packet) are illustrative and are outside this list.
