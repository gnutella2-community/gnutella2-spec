# A first search, step by step

This page follows one search from the question to the result, with the bytes of each packet. It is a search through one hub: a leaf asks a hub that it is connected to, and everything travels over TCP. It needs no [UDP header](udp-header.md), no query key and no return address ([search#H4](search.md#what-the-wiki-says)).

**Status.** Worked example. The bytes are synthetic: they are not the output of a client. The rules come from the pages that each step cites. No run is recorded.

## The three nodes

| Node | Role | Address | What it has |
|---|---|---|---|
| The searcher | Leaf that can accept TCP connections | 192.0.2.1 | It looks for the word `example` |
| The hub | Hub | 198.51.100.2 | 42 leaves, two of which are the other nodes of this page |
| The answering node | Leaf that cannot accept TCP connections | 192.0.2.7 | The file `example.txt` of 1000 bytes |

Every port is 6346. The addresses are reserved for documentation, and the GUIDs and the hash are invented. The integers are little-endian. When a direction of the connection is [compressed](compression.md), these are the bytes before compression.

## Before the search

1. Each leaf has [opened a TCP connection](tcp-connection.md) to the hub.
2. The nodes have sent each other `/LNI`. The answering node sends [neighbour-information#V1](neighbour-information.md#examples).
3. The answering node has sent the hub its query hash table, in the packets [query-hash-tables#V1 to V2](query-hash-tables.md#examples). The bit for the word `example` is full in it. Without this table, three inspected clients do not send the leaf the search of another node ([query-hash-tables#R1 to R3](query-hash-tables.md#how-the-inspected-clients-use-a-table)).

## The exchange

```mermaid
%% id: exchange
sequenceDiagram
  accTitle: The five packets of a first search
  accDescr: The searcher sends a query to the hub. The hub acknowledges it, and sends the query to the answering node. The answering node sends its result to the hub, and the hub passes it on to the searcher.
  participant S as Searcher (leaf)
  participant H as Hub
  participant A as Answering node (leaf)
  Note over S,A: Both TCP connections are open, and the hub has the table of the answering node
  S->>H: V1: /Q2, the query
  H->>S: V2: /QA, the acknowledgement
  H->>A: V3: /Q2, the same query
  A->>H: V4: /QH2, the result
  H->>S: V5: /QH2, the same result, one hop more
```

**Diagram.** Worked example, synthetic: no client sent these packets. V1 to V5 are the packets of [the table below](#the-packets), and [the steps](#what-each-node-does) give the claims behind them. The order belongs to this example. An acknowledgement goes out as soon as the hub can send it ([search#H1](search.md#what-the-wiki-says)), but no rule on this page puts V2 before V3.

## The packets

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The searcher sends the query to the hub | `/Q2` | `4C 1C 51 32 48 07 44 4E 65 78 61 6D 70 6C 65 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V2 | The hub acknowledges it | `/QA` | `4C 2D 51 41 48 04 54 53 00 B9 55 69 40 08 44 C6 33 64 02 CA 18 2A 00 40 06 53 CB 00 71 03 CA 18 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V3 | The hub sends the query to the answering node | `/Q2` | `4C 1C 51 32 48 07 44 4E 65 78 61 6D 70 6C 65 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V4 | The answering node sends its result to the hub | `/QH2` | `54 7C 51 48 32 48 10 47 55 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 48 06 4E 41 C0 00 02 07 CA 18 08 46 57 48 06 4E 48 C6 33 64 02 CA 18 44 3C 48 50 19 55 52 4E 73 68 61 31 00 40 41 42 43 44 45 46 47 48 49 4A 4B 4C 4D 4E 4F 50 51 52 53 48 0F 44 4E E8 03 00 00 65 78 61 6D 70 6C 65 2E 74 78 74 10 55 52 4C 50 02 43 53 43 02 00 00 00 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |
| V5 | The hub passes the result on to the searcher | `/QH2` | `54 7C 51 48 32 48 10 47 55 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 48 06 4E 41 C0 00 02 07 CA 18 08 46 57 48 06 4E 48 C6 33 64 02 CA 18 44 3C 48 50 19 55 52 4E 73 68 61 31 00 40 41 42 43 44 45 46 47 48 49 4A 4B 4C 4D 4E 4F 50 51 52 53 48 0F 44 4E E8 03 00 00 65 78 61 6D 70 6C 65 2E 74 78 74 10 55 52 4C 50 02 43 53 43 02 00 00 01 10 11 12 13 14 15 16 17 18 19 1A 1B 1C 1D 1E 1F` |

## What each node does

The numbers are those of the packets V1 to V5.

1. The searcher chooses a GUID for this search, here `10` to `1F`, and puts it in the payload. The child `DN` holds the word. There is no child `UDP`, so the replies come back over the connection ([search#H3](search.md#what-the-wiki-says), [search#H4](search.md#what-the-wiki-says)).
2. The hub acknowledges the query, because it did not come from another hub. The payload is the GUID of the search. `TS` is the time at the hub. `D` names the hub itself with its 42 leaves, and `S` another hub that the searcher can try ([search#H10](search.md#what-the-wiki-says), [search#H12](search.md#what-the-wiki-says)). This packet holds no result. The search can still find nothing.

   A hub also searches its own files, passes the query of a leaf to the neighbouring hubs that may have a match, and names every neighbouring hub in a `D` ([search#H1](search.md#what-the-wiki-says), [search#H5](search.md#what-the-wiki-says), [search#H12](search.md#what-the-wiki-says)). This example leaves that out.
3. The hub looks up the word in the table of the answering node, finds it full and sends the query there ([query-hash-tables#H10](query-hash-tables.md#what-the-wiki-says)). It sends the bytes that it received ([packet-structure#H9](packet-structure.md#what-the-wiki-says)).
4. The answering node compares the word with the names of its files. Its result says who it is in `GU` and `NA`, that it is firewalled in `FW`, and which hub it is connected to in `NH`. `H` describes the file. The payload is a hop count of 0, then the GUID of the search ([query-hit#H1 to H3](query-hit.md#what-the-wiki-says), [query-hit#H6](query-hit.md#what-the-wiki-says)).
5. The GUID in the payload belongs to no search of the hub. The hub raises the hop count to 1 and passes the packet on to the searcher. In V5, only the hop count differs from V4 ([query-hit#H1](query-hit.md#what-the-wiki-says)).

The searcher finds the GUID of its search in the last 16 bytes of the payload. It then reads the result:

| Field | Value | From |
|---|---|---|
| Name | `example.txt` | The text in `DN` |
| Size | 1000 bytes | The first four bytes of `DN`, because there is no `SZ` |
| Hash | A SHA-1, `40` to `53` | `URN`, after the string `sha1` and a zero byte |
| Who has it | The answering node | An empty `URL` |
| Other sources | 2 | `CSC` |

[Answering a search](query-hit.md#the-results) explains each field. The answering node cannot accept TCP connections, so the searcher cannot connect to it to get the file. It can [ask the node to connect back](push.md) through the hub in `NH`. The example goes on in [routes to a node or a search](routing.md#example), which shows how the hub finds the way for the result and for that request.

## Two kinds of GUID

The GUID of the search is the payload of V1, V2 and V3, and the end of the payload of V4 and V5. The GUID in `GU` is another one: it names the answering node, and is the one to use in a [`/PUSH`](push.md#the-packet-push).

The [fixtures](../tests/first-search.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them, compares them with the page, and checks that V2 is [search#V4](search.md#examples), that V4 is [query-hit#V1](query-hit.md#example), and that V5 differs from V4 in the hop count alone.

## Related pages

[Searching through hubs](search.md) describes the four packets of a search and how to go on with other hubs over UDP. [Telling a hub what a node shares](query-hash-tables.md) covers the table. [Downloading a file](download.md) goes on from the result. [Claims and evidence](../evidence.md) says what a synthetic example shows.
