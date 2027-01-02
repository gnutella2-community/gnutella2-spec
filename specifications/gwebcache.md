# Finding hubs through a GWebCache

**Status.** Working description. The source claims come from reading seven clients at pinned commits on 23 and 30 December 2026. No run is recorded.

A GWebCache is an HTTP service that keeps two lists: addresses of nodes and addresses of other caches. A client that seeks hubs can ask one for candidate addresses. This page covers three things: how a request selects Gnutella2, which lines of the answer carry candidates, and where the cache's part ends and the G2 handshake begins.

It does not specify GWebCache. [Finding hubs and keeping connections](connections.md) lists the other ways to find hubs. [Opening a TCP connection](tcp-connection.md) describes the handshake. [Claims and evidence](../evidence.md) defines the kinds of evidence.

## When to ask a cache

GWebCaches are scripts on the web servers of volunteers. The developers' guide sets these limits for a client (H7, H8, H10):

- Ask a cache only when there is no other way to find hosts. The client's own list of hosts and the headers of the handshake come first. At its start, a client should try about 20 addresses from its list before it asks a cache.
- Send at most one request an hour.
- Pick a cache at random from a list, and do not write the addresses of caches into the program itself. A default list can come with it.
- When a cache cannot be reached, or answers with an error or with something that has not the form of [the lines below](#the-answer), remove it from the list and do not ask it again.

## The request

A client sends an HTTP GET request with its parameters in the query (H1). The table gives the parameter that asks for addresses, and those that name the network and identify the client.

| Parameter | What it does | Claims |
|---|---|---|
| `get=1` | Asks for the stored nodes and caches. The answer can hold either kind or both | H1 |
| `net=gnutella2` | Names the network. The developers' guide has `net=shareaza` in its examples | H2, H3 |
| `client` | Identifies the client. The inspected request paths send a [vendor code](../identifiers/vendors.md) of four characters, and some append the version | H4, R1 to R7 |
| `version` | Gives the version when it does not follow the code in `client` | H4, R4 to R7 |
| `ping=1` | Asks for the pong line. Optional | H9, R1, R2, R4, R5 |

The guide describes the code as four uppercase letters, and the version after it as at most 16 characters (H4). All seven inspected request paths send `get=1` (R1 to R7). Six set `net=gnutella2`. GnucDNA uses that value unless the application that embeds it supplies another (R6).

## The answer

Each line of an answer starts with a letter or a digit, and vertical bars separate its fields (H5). The lines have these layouts. The first four come from the developers' guide, GWC2, and the last two from a page of the Shareaza wiki, GWCWIKI.

```text
H|address:port|age
U|address of a cache|age
I|pong|name and version of the cache
I|net-not-supported
I|pong|name and version of the cache|networks
I|support|network
```

- An `H` line gives the address of a node, which is a candidate, and a `U` line gives the address of a cache. The age is the number of seconds since the address was submitted (H5, B2).
- A pong line can name the networks that the cache serves, joined by hyphens (H6).
- The guide says that a client should allow further fields and other lines of the same form (H5).

## Example

The exchange is synthetic: the names and versions are invented, and the addresses are reserved for documentation. A leaf that knows no hub asks a cache. The empty line that ends the headers is not shown.

```text
GET /gwc.php?client=TEST1.0&net=gnutella2&get=1&ping=1 HTTP/1.1
Host: cache.example.net
Connection: close
```

The body of the answer:

```text
I|pong|ExampleCache 1.0|gnutella2
H|198.51.100.2:6346|1200
H|203.0.113.9:6346|4380
U|http://gwc.example.org/gwc.php|86400
```

The leaf uses the lines as follows:

1. The pong line names `gnutella2`, so the cache serves the network.
2. The two `H` lines are candidates. The leaf adds both to its list of hubs. Their ages, 20 and 73 minutes, say when someone submitted the address, and not whether the node is still there (B2).
3. The `U` line is another cache. The leaf adds it to its list of caches for a later time.
4. The leaf opens a TCP connection to the first candidate, 198.51.100.2 at port 6346. [The three blocks](tcp-connection.md#the-three-blocks) shows how this connection goes on. The leaf keeps it if the two agree on Gnutella2 and the other node is a hub. Otherwise it tries the second candidate.
5. If neither candidate becomes a neighbour, the leaf tries the hubs that they name in their refusals. It does not ask a cache again within the hour (H7).

## From a candidate to a hub

| ID | Claim | Kind and evidence |
|---|---|---|
| B1 | After a TCP connection opens, a successful handshake has three header blocks. The two nodes agree on `application/x-gnutella2` in both directions through `Accept` and `Content-Type`. The header `X-Hub` declares the role of its sender. Either of the last two blocks can carry an error instead of the acceptance. | History. HANDSHAKE, revision 2883, sections *Handshaking* and *Headers*. |
| B2 | An `H` line supplies a candidate address. It does not establish that the node is reachable now, or which protocol and role it will negotiate. | Inferred from H5 and B1. An `H` line in the layout of GWC2 holds an address, a port and an age. None of them states a role. |

```mermaid
%% id: bootstrap
sequenceDiagram
  accTitle: From a GWebCache to a hub
  accDescr: A leaf asks a GWebCache for addresses over HTTP, and the answer names candidates and other caches. The leaf then opens a TCP connection to the first candidate. The leaf sends block 1 of the handshake, and the candidate sends block 2. If the two agree on Gnutella2 and the candidate is a hub, the leaf sends block 3 and the two are neighbours. Otherwise block 2 or block 3 can refuse, and the leaf tries the next candidate.
  participant L as Leaf
  participant C as GWebCache
  participant H as First candidate
  Note over L,C: HTTP, to get addresses
  L->>C: GET with net=gnutella2, get=1 and ping=1
  C->>L: Pong line, H lines and U lines
  Note over L: Adds the H lines to its list of hubs<br>and the U lines to its list of caches
  Note over L,H: Gnutella2, to become neighbours
  L-->>H: Opens a TCP connection
  L->>H: Handshake, block 1
  H->>L: Handshake, block 2
  alt Both agree on Gnutella2, and the candidate is a hub
    L->>H: Handshake, block 3
    Note over L,H: The two nodes are neighbours
  else Otherwise
    Note over L,H: Block 2 or block 3 can refuse,<br>and the leaf tries the next candidate
  end
```

**Diagram.** Worked example, synthetic. It shows the request and the answer of [the example](#example), and its steps 2 to 4 ([H1](#what-the-documents-say), [H3](#what-the-documents-say), [H5](#what-the-documents-say), [H9](#what-the-documents-say)). The cache gives candidates only ([B2](#from-a-candidate-to-a-hub)), and the connection to one of them is a separate exchange ([B1](#from-a-candidate-to-a-hub)). The choice of the cache and of the first candidate is not shown: [When to ask a cache](#when-to-ask-a-cache) gives the limits ([H7](#what-the-documents-say), [H8](#what-the-documents-say), [H10](#what-the-documents-say)).

## What the inspected clients request

The table gives the parameters of a request for hubs other than `get` and `net`, without the value of the version. None of the inspected paths uses `net=shareaza` by default. R1 and R2 also cover a request for caches.

| ID | Other parameters | Kind and evidence |
|---|---|---|
| R1 | Shareaza: `hostfile=1`, `ping=1`, `pv=4`, `client=RAZC` with the version appended, and `getleaves=1`, `getnetworks=1`, `getclusters=0`, `getvendors=1`, `getuptime=1`. A request for caches has `urlfile=1` in place of `hostfile=1`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DiscoveryServices.cpp`, `CDiscoveryServices::RunWebCacheGet`. Sending, when the query is for G2. |
| R2 | Envy: as R1, for both kinds of request, with `client=ENVY` in place of `client=RAZC`. | Source. ENVY, commit `7737356f8054643e56894302a60483b476532aa1`, `Envy/DiscoveryServices.cpp`, `CDiscoveryServices::RunWebCacheGet`. Sending, when the query is for G2. |
| R3 | gtk-gnutella: `client=GTKG` with the version appended. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/gwc.c`, `gwc_get_hosts` and `CLIENT_INFO`. Sending. |
| R4 | g2cd: `hostfile=1`, `client=G2CD`, `version`, `ping=1`. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2KHL.c`, `HTTP_GET_PARAM` in a build with libcurl and `HTTP_REQ_MID` in a build without it. Sending. |
| R5 | Quazaa: `ping=1`, `client=QAZA`, `version`. A build that defines `QT_DEBUG` has `client=QAZB`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Discovery/gwc.cpp`, `CGWC::doQuery`, and `Quazaa/quazaaglobals.cpp`, `CQuazaaGlobals::VENDOR_CODE`. Sending. |
| R6 | GnucDNA: `client=GDNA`, `version`. The network and the vendor code are defaults. The embedding application can replace them through `CDnaPrefs::SetNetworkName` in `DnaPrefs.cpp` and `CDnaCore::SetClientCode` in `DnaCore.cpp`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Control.cpp`, `CG2Control::TryConnect`, and `GnuCache.cpp`, `CGnuCache::WebCacheGetRequest`, `WebCacheWorker` and `CGnuCache::WebCacheDoRequest`. Sending. |
| R7 | Sharelin: `support=1`, `client=SHLN`, `version`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/discovery.cpp`, `Discovery::tick`. Sending. |

Two consequences follow for a cache.

- **The parameter `client` has two forms.** R1 to R3 append the version to the vendor code, as GWC2 describes. R4 to R7 send the vendor code alone and the version in a parameter of its own, as GWCWIKI describes. In both forms the first four characters are the [vendor code](../identifiers/vendors.md).
- **`hostfile=1` is not always present.** R3, R5, R6 and R7 send `get=1` without `hostfile=1` or `urlfile=1`.

## What the inspected clients read in the answer

This table covers gtk-gnutella, g2cd, Quazaa, GnucDNA and Sharelin.

| ID | Claim | Kind and evidence |
|---|---|---|
| A1 | gtk-gnutella reads the address and port of an `H` line and passes over its age. It reads the address of a `U` line only when another vertical bar follows it, as before an age. It passes over `I` lines. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/gwc.c`, `gwc_host_line`. Reading. |
| A2 | g2cd reads the address and port of an `H` line, and its age when present. It reads the address of a `U` line. In an `I` line it reads the number that follows the fields `access` and `period`. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2KHL.c`, `gwc_handle_line`. Reading. |
| A3 | Quazaa reads the address and port of an `H` line and the address of a `U` line. It looks for `gnutella2` among the networks of a pong line. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Discovery/gwc.cpp`, `CGWC::requestCompleted`. Reading. |
| A4 | GnucDNA reads the address and port of an `H` line and the address of a `U` line. It also reads the older form, one address per line without a letter. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuCache.cpp`, `CGnuCache::WebCacheParseResponse`. Reading. |
| A5 | Sharelin uses the addresses of the `H` and `U` lines only if the answer also has a support line for `gnutella2`, in any position. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/g2net/discovery.cpp`, `Discovery::HandleGwcReply`. Reading. |

All five accept the letter that starts a line in upper and lower case. Sharelin asks for the support line with `support=1` (R7). A cache that answers without that line gives Sharelin no hub (A5).

## What the documents say

This page cites two documents that describe the interface: a developers' guide, GWC2, and a page of the Shareaza wiki, GWCWIKI. The [source catalogue](../sources.md) lists both.

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A client sends an HTTP GET request with its parameters in the query. `get=1` asks for the stored nodes and caches. The answer can hold either kind or both. | History. GWC2, version 1.9.4, Steps 2, 3 and 5. |
| H2 | The parameter `net` names a network. The guide's two example requests use `net=shareaza`. A cache that does not serve the network adds a line that says so, and it can return a cache that does. | History. GWC2, version 1.9.4, section *Extras: Using the "Network" Parameter*. |
| H3 | For Gnutella2 the wiki page gives `net=gnutella2`. | History. GWCWIKI, revision 11518, section *Specification 2*. |
| H4 | The guide's parameter `client` holds four uppercase letters that identify the client, then a version of at most 16 characters. The wiki page has a parameter `version` beside `client`. | History. GWC2, version 1.9.4, Step 2. GWCWIKI, revision 11518, section *Specification 2*. |
| H5 | Each line of an answer starts with a letter or a digit, and vertical bars separate its fields. The guide defines lines that start with `H`, `U` and `I`. An `H` line gives the address of a node, and a `U` line the address of a cache. Both also hold an age, which is the number of seconds since the address was submitted. A client should allow further fields and other lines of the same form. | History. GWC2, version 1.9.4, Step 3. |
| H6 | The pong line can also name the networks that the cache serves, joined by hyphens. The parameter `support` asks for details of the cache, and the page's example answer is a support line for `gnutella2`. | History. GWCWIKI, revision 11518, sections *Specification 2* for the pong line and *Specification 2.1* for the support line. |
| H7 | A client must use GWebCache only if it has no other way to discover hosts: its internal host cache and the `X-Try` headers have priority. It must not send more than one request an hour. It picks a cache at random from its list. The URLs of caches must not be hardcoded, but a default list can come with the client. | History. GWC2, version 1.9.4, sections *Summary of Important Things to Remember*, Step 1 and Step 2. |
| H8 | A client must not ask a cache again that it failed to contact. It must also remove a cache that answers with an HTTP error, with a response that starts with `ERROR`, or with something that it cannot parse. | History. GWC2, version 1.9.4, section *Summary of Important Things to Remember* and Step 2. |
| H9 | A cache includes the pong line, with its version, in the answer to a ping request. A client can combine requests of different kinds. | History. GWC2, version 1.9.4, Steps 2 and 3. |
| H10 | A client that needs addresses must first try its internal host cache. At its start, it should try about 20 addresses from there, and only then contact a GWebCache. | History. GWC2, version 1.9.4, Step 5. |

H2 and H3 give two names. No source read here says that `shareaza` and `gnutella2` name the same network for a cache.

## Open questions

- Does any cache treat `net=shareaza` and `net=gnutella2` as the same network?
- What do caches in use answer when `net` is missing?
- How does a hub announce itself to a cache? This page covers requests for addresses and the answers to them.
