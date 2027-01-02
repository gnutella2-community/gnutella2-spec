# Telling a hub what a node shares

A hub does not send every [search](search.md) to every node. Each node gives its hubs a query hash table: a compact table of the words and hashes for which it may have a match. When a node has given its table, the hub sends it a search only if the table says that a match is possible. A node sends its table, and each change to it, in the packet `/QHT`.

This page covers what goes in the table, the two forms of the packet, and what a hub does with the tables. [The word hash](word-hash.md) covers the function that turns a word into a place in the table. The formats come from the wiki (H1 to H11). Six inspected clients follow them in part (W1 to W12, R1 to R4).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading six clients on 29 and 30 December 2026, and W11 and W12 from reading one of them again on 2 January 2027, each at a pinned commit. No run is recorded.

## The table

A table has 2^N bits. Each bit stands for one value of the word hash, computed with *n* = N. A bit of 1 means *empty*: nothing that the node shares has that value. A bit of 0 means *full* (H2).

Different words can have the same value. A full bit therefore says only that a match is possible. In a complete and current table, an empty bit is certain: the node has no match for the word (H1). This needs two nodes that divide a text into words, and hash them, in the same way. For letters outside ASCII, the inspected clients do not all do so ([word-hash](word-hash.md#letters-outside-ascii)).

For the value *v*, the bit is in byte *v* div 8 of the table, counted from 0. In that byte it is bit *v* mod 8, where bit 0 is the least significant (H5).

## What goes in the table

To fill a table, start with every bit at 1. For each file that the node shares, compute the word hash of these strings, and set the bit of each result to 0:

- **Each word** that a search could match. A word is a run of letters and digits that is not made of digits alone (H2, H3).
- **The start of each longer word.** If the word has five characters or more, add the word without its last character, and without its last two. The table then also lets a search for `match` through to a node that has `matches` (H4).
- **Each hash of the file,** as one string that is not divided into words, such as `urn:sha1:` followed by the hash in Base32. A root of a TigerTree starts with `urn:tree:tiger/:`. For a bitprint, which joins a SHA-1 and a TigerTree root, add the two as separate strings (H3). [The strings for hashes](#the-strings-for-hashes) lists the other kinds.

The function lowers the case of each character first ([word-hash#H2](word-hash.md#what-the-wiki-says)). For a hash, it takes every character of the string, the colons included (H3).

The shorter forms of a word are for the table (H4). To look up a search, a node hashes each whole word in lower case, without shorter forms (*Inferred* from H4 and H10).

### The strings for hashes

| Hash | String | Claims |
|---|---|---|
| SHA-1 | `urn:sha1:`, then the hash in Base32 | H3, W6, W7, W9, R4 |
| TigerTree root | `urn:tree:tiger/:`, then the root in Base32 | H3, W6, W7, R4 |
| TigerTree root | `urn:ttr:`, then the root in Base32 | W7 |
| eD2k | `urn:ed2khash:`, then the hash in hexadecimal | W6, R4 |
| eD2k | `urn:ed2k:`, then the hash in hexadecimal | W7 |
| MD5 | `urn:md5:`, then the hash in hexadecimal | W6, W7, R4 |
| BitTorrent info hash | `urn:btih:`, then the hash in Base32 | W6, R4 |

The Base32 strings have no padding. The wiki gives examples of `urn:sha1:` and `urn:tree:tiger/:`. The inspected clients have two strings for eD2k, which give different values. A node can add both (*Inferred*).

## Sending the table: /QHT

`/QHT` travels over the TCP connection between the node and its hub (H6, H11). The inspected writers send it without children (W1 to W3, W11). The first byte of its payload is a command: 0 for a reset, 1 for a patch (H7, H8).

A node first sends a reset, which gives the size of the table. It then sends a patch, which fills it. When its files change, it can send a patch with the changes alone (H6, H7).

### The reset

A reset establishes a new table with every bit empty (H7). Its payload has 6 bytes:

| Size in bytes | Field | Value |
|---|---|---|
| 1 | Command | 0 |
| 4 | Size of the table in bits | 2^N |
| 1 | Infinity | 1 |

The wiki calls the size a number of entries. In Gnutella2 an entry has one bit. The size is an integer of 32 bits in the byte order of the packet ([data-types#H1](data-types.md#what-the-wiki-says)), and the inspected writers use little-endian (W1 to W3, W11). GnucDNA copies the size as it is in memory, so this holds on x86 (W2). The *infinity* comes from the similar message of Gnutella, and is always 1 here (H7).

### The patch

A patch has 2^N bits, as many as the table. A bit of 1 changes the bit at the same place in the table, and a bit of 0 leaves it: the new table is the old table XOR the patch (H8). So the first patch after a reset has a 1 at each full bit.

The node can compress the patch with deflate, and can divide it over several packets. It compresses the whole patch first and divides the result (H8). The payload of each packet starts with 5 bytes, and its part of the patch follows:

| Size in bytes | Field | Value |
|---|---|---|
| 1 | Command | 1 |
| 1 | Number of this part | The first part has number 1 in the inspected writers (W1 to W3, W11) |
| 1 | Number of parts | The total for this patch |
| 1 | Compression | 0 for none, 1 for deflate |
| 1 | Bits for each entry | 1 |

The parts must be sent in order (H8). The wiki says not to compress the patch when the TCP connection itself is compressed (H6). The compressed data of the inspected writers is in the zlib format, which puts a header of two bytes before the deflate data and a checksum after it (W1 to W3, W11).

To read a patch, a node joins the data that follows the 5 bytes in each part, in order. If the compression is 1, it decompresses the joined data as one stream. The result is as long as the table, 2^N / 8 bytes, and is applied to it with XOR (H8).

## When to send

A node must keep the hubs that it is connected to up to date (H6). It should send `/QHT` when its table changes (H11). For a hub, whose table changes often, the wiki finds a minimum of one minute between updates effective (H9). Shareaza sends a new version only when the one that it sent before is more than a minute old (W12).

The table should be large enough to stay mostly empty. Ideally, less than 1% of the bits of a leaf's table are full (H9). The example in the wiki and GnucDNA use N = 20 (H2, W2). Such a table takes 128 KB before compression.

## What a hub does with the tables

### Its own table

A hub combines its own table with those of its leaves, and gives the result to its neighbouring hubs. A bit is full in the combined table if it is full in one of the tables: with tables of the same size, this is an AND of the bits (H9). When a leaf sends a patch, the hub updates the table of that leaf, then the combined table, and queues an update for the neighbouring hubs (H11).

Tables can differ in size. One full bit of a smaller table then fills several bits of the combined table, and several bits of a larger table fall on one bit (H9). The word hash makes this simple, because its [last step](word-hash.md#the-algorithm) takes the highest bits: the value for a smaller N is the value for a larger N without its last bits.

### Choosing where to send a search

Before a hub sends a [query](search.md#the-query-q2) to a connection that has given it a table, it looks up the words and hashes of the query in that table (H10):

1. If one of the hashes is full, it sends the query.
2. If the query has words and at least two thirds of them are full, it sends the query.
3. Otherwise it does not send it there.

The words come from the text and from the metadata of the query. A quoted phrase counts as its words. Words that the query excludes do not count (H10). Not every inspected client follows this rule. When a query has hashes, Shareaza looks only at them, and GnucDNA needs every word and hash to be full (R1, R3).

Choosing where to send a query is a separate step from finding the files that match it. For the second, the wiki says that a query with URNs matches by its URNs alone ([search#H6](search.md#what-the-wiki-says)).

This rule is about a connection that has given a table. Without one, the three inspected clients do not pass the search of another node to a leaf (R1 to R3).

## Examples

The bytes are synthetic: they are not the output of a client. The node shares one file, the `example.txt` of [the example of a query hit](query-hit.md#example), and chose N = 20. These strings go in its table:

| String | Word hash | Byte | Bit |
|---|---|---|---|
| `example` | 292730 | 36591 | 2 |
| `exampl` | 931386 | 116423 | 2 |
| `examp` | 758425 | 94803 | 1 |
| `txt` | 445579 | 55697 | 3 |
| `urn:sha1:IBAUEQ2EIVDEOSCJJJFUYTKOJ5IFCUST` | 655573 | 81946 | 5 |

The node sends V1, then V2. The patch of V2 has 131072 bytes, all 0 except for the bits in the table above. It is compressed, and fits in one packet. The search in [the example of a query](search.md#examples) has the word `example`, which is full, so by the rule above a hub sends that search to this node (H10).

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/QHT`, a reset | `50 06 51 48 54 00 00 00 10 00 01` |
| V2 | `/QHT`, a patch | `50 AE 51 48 54 01 01 01 01 01 78 DA ED D0 41 0D 00 30 08 04 30 42 78 4C 06 FE 55 EE 3D 09 BB B4 12 5A 05 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 40 A0 51 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 C0 E3 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 F8 DB 2A 00 00 00 00 00 00 00 00 00 00 00 00 C8 D4 0A 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 20 CA 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 52 5C F7 30 00 33` |

[The structure of a packet](packet-structure.md) explains the control byte and the length. The [fixture](../tests/query-hash-tables.json) holds the same bytes with their names and payloads. `tools/check.py` builds the packets from it, decompresses the patch, and compares its bits with the word hashes. Another compressor can give other bytes for the same patch.

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | gtk-gnutella writes the reset and the patch in the forms above, with the size in little-endian order and parts numbered from 1. It compresses the patch in the zlib format when that makes it smaller. It turns the bits of each byte around, because it numbers them in the other direction for Gnutella. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qht_reset`, `g2_build_qht_patch`; `src/core/qrp.c`, `qrt_diff_1`, `qrt_step_compress`, `qrt_compressed`, `qrt_update_send_next`; `src/core/g2/node.c`, `g2_node_send_qht_reset`, `g2_node_send_qht_patch`; `src/lib/zlib_util.c`, `zlib_deflater_alloc`. Writing. |
| W2 | GnucDNA writes the same forms, for a table of 2^20 bits. It copies the size as it is in memory, which is little-endian on x86. It compresses the patch in the zlib format and divides it into parts of at most 2048 bytes, numbered from 1. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Control.cpp`, `CG2Control::Send_QHT`; `G2Protocol.cpp`, `CG2Protocol::Encode_QHT`; `G2Protocol.h`, `G2_QHT_Reset`, `G2_QHT_Patch`; `GnuWordHash.h`, `G2_TABLE_BITS`. Writing. |
| W3 | Quazaa writes the same forms, with the size in little-endian order. It compresses the patch in the zlib format and divides it into parts of at most 2048 bytes, numbered from 1. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhashtable.cpp`, `CQueryHashTable::patchTo`; `Quazaa/NetworkCore/queryhashtable.h`, `G2_QHT_PATCH`; `Quazaa/NetworkCore/zlibutils.cpp`, `ZLibUtils::compressBuffer`. Writing. |
| W4 | Shareaza puts in its table the words of the name of each shared file, with the folders below the shared folder, and the indexed words of its metadata. For a word of five characters or more without a digit, outside Japanese and Chinese scripts, it adds the two shorter forms of H4. It adds the URNs of the SHA-1, TigerTree, eD2k, MD5 and BitTorrent hashes that it has. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LibraryDictionary.cpp`, `CLibraryDictionary::AddFile`, `CLibraryDictionary::ProcessFile`, `CLibraryDictionary::ProcessPhrase`, `CLibraryDictionary::ProcessWord`; `shareaza/SharedFile.cpp`, `CLibraryFile::GetSearchName`, `CLibraryFile::GetMetadataWords`; `shareaza/Keywords.h`, `IsWord`; `shareaza/QueryHashTable.cpp`, `CQueryHashTable::MakeKeywords`, `CQueryHashTable::AddHashes`. Writing. |
| W5 | gtk-gnutella adds a word, and shorter forms of it that leave out up to five characters at its end. A shorter form has more than three bytes in UTF-8. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/qrp.c`, `unique_substr`; `src/core/qrp.h`, `QRP_MIN_WORD_LENGTH`, `QRP_MAX_CUT_CHARS`. Writing. |
| W6 | For the hashes of W4, Shareaza adds these strings: `urn:sha1:`, `urn:tree:tiger/:` and `urn:btih:` with the hash in Base32, and `urn:ed2khash:` and `urn:md5:` with the hash in hexadecimal. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QueryHashTable.cpp`, `CQueryHashTable::AddHashes`; `shareaza/Hashes/Hash.hpp`, `toUrn`; `shareaza/Hashes/HashDescriptors.cpp`, `urns`; `shareaza/Hashes/HashDescriptors.hpp`, `encoding`. Writing. |
| W7 | Sharelin adds `urn:sha1:` and `urn:tree:tiger/:` with the hash in Base32, and `urn:ed2k:` and `urn:md5:` with the hash in hexadecimal. It also adds the TigerTree root after `urn:ttr:`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/share/localqht.cpp`, `LocalQht::update`; `src/common/hashes.hpp`, `SHA1`, `TTR`, `ED2K`, `MD5`. Writing. |
| W8 | GnucDNA adds `urn:sha1:` followed by the SHA-1 string that it holds, and no other hash. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuShare.cpp`, `CGnuShare::LoadFiles`; `GnuFileHash.cpp`, `HashWorker`; `Conversions.cpp`, `HashIDtoTag`; `GnuWordHash.cpp`, `CGnuWordHash::InsertString`. Writing. |
| W9 | Quazaa adds `urn:sha1:` with the hash in Base32, and no other hash. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/ShareManager/sharemanager.cpp`, `CShareManager::buildHashTable`; `Quazaa/NetworkCore/Hashes/hash.cpp`, `CHash::toURN`, `CHash::toString`. Writing. |
| W10 | The function of gtk-gnutella that adds a shared file to the table adds the words of its name and their aliases. It adds no hash. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/qrp.c`, `qrp_add_file`. Writing. |
| W11 | Shareaza writes the reset and the patch in the forms above, with the size in little-endian order, an infinity of 1, parts numbered from 1 and one bit for each entry. It compresses the patch in the zlib format. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QueryHashTable.cpp`, `CQueryHashTable::PatchTo`. Writing. |
| W12 | After its table has changed, Shareaza sends it to each neighbouring hub that takes one, but only when the version that it sent there before is more than a minute old. When the size of the table is the same as before, it sends a patch with the changes alone. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/Neighbour.cpp`, `CNeighbour::OnRun`; `shareaza/QueryHashTable.cpp`, `CQueryHashTable::PatchTo`. Writing. |

## How the inspected clients use a table

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | Before Shareaza sends a query over TCP to a neighbour whose table it has, it tests the query on that table, and does not send it if the test fails. When the query has hashes, Shareaza looks only at them, and one of them must be full. When the query has no hash, it counts the words: with three or more, two thirds must be full, and with fewer, all of them. It does not send a leaf the search of another node before it has a table from that leaf. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QueryHashTable.cpp`, `CQueryHashTable::Check`; `shareaza/Neighbour.cpp`, `CNeighbour::SendQuery`. Reading. |
| R2 | Quazaa sends the query if one of its hashes is full. If none is, it counts the words as in R1, and needs at least one word. It does not send a search to a leaf that has given no table. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhashtable.cpp`, `CQueryHashTable::checkQuery`; `Quazaa/NetworkCore/neighboursrouting.cpp`, `CNeighboursRouting::routeQuery`. Reading. |
| R3 | GnucDNA passes a query on to a G2 node only if all the words and hashes that it takes from the query are full in the table of the node. The words can be made of digits alone. Before a node has given a table, every bit counts as empty. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuWordHash.cpp`, `CGnuWordHash::LookupQuery`, `CGnuWordHash::BreakupName`; `G2Control.cpp`, `CG2Control::Send_Q2`; `G2Node.cpp`, `CG2Node::SetConnected`. Reading. |
| R4 | To look up a hash, g2cd has functions for the strings `urn:sha1:`, `urn:tree:tiger/:` and `urn:btih:` with the hash in Base32, and `urn:ed2khash:` and `urn:md5:` with the hash in hexadecimal. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2QHT.c`, `g2_qht_search_add_sha1`, `g2_qht_search_add_ttr`, `g2_qht_search_add_bth`, `g2_qht_search_add_ed2k`, `g2_qht_search_add_md5`. Reading. |

Each row in the two tables says what the cited code does at the cited commit. It does not say that a release did so or that the network carries the packet.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | Neighbouring nodes exchange tables that describe the content that each can reach. A table shows with certainty that a node cannot give a match, or that it may give one. | History. WORDHASH, revision 85162, sections *Introduction* and *Table Properties*. |
| H2 | A table has 2^N bits, one for each value of the word hash. A bit of 1 is empty, and a bit of 0 is full. With N = 20, a table takes 128 KB (131,072 bytes) when it is stored without compression. An application hashes each plain-text word and URN that a search could match. | History. WORDHASH, revision 85162, section *Table Content*. |
| H3 | A word is a string of alphanumeric characters that are not all numeric. A URN is hashed as one complete string. A bitprint is added as its SHA-1 and its TigerTree root. Other URNs should be in their most natural form. The examples start with `urn:sha1:` and `urn:tree:tiger/:`. | History. WORDHASH, revision 85162, sections *Word Hashing* and *URNs - A Special Case*. |
| H4 | For words of five characters or more, a node adds the word, the word without its last character, and the word without its last two. This lets a search match the start of a word. | History. WORDHASH, revision 85162, section *Word Prefix Extensions*. |
| H5 | The byte of a value is the value shifted right by 3, and the bit is its lowest three bits. Bit 0 is the least significant. | History. WORDHASH, revision 85162, section *Table Access*. |
| H6 | Nodes must keep neighbouring hubs up to date with their latest table. They may send a patch with only the difference. Compression should not be applied if the TCP link is compressed. | History. WORDHASH, revision 85162, section *Table Exchange*. |
| H7 | The reset has a command byte of 0, the table size in entries in 32 bits, and an infinity of one byte that must be 1 in Gnutella2. It establishes a new, clear table in place of any existing one. | History. QHT, revision 2899, sections *Payload* and *Reset*. |
| H8 | The patch has a command byte of 1, the number of the part, the count of parts, the compression (0 for none, 1 for deflate) and the bits of an entry, which must be 1. The data follows. The whole patch is compressed, not each part, and the parts must be sent in order. The uncompressed patch is as large as the table, and is applied with XOR. | History. QHT, revision 2899, sections *Payload* and *Patch*. |
| H9 | A hub must keep an aggregate table of its own content and the tables of its leaves, and supplies it to neighbouring hubs. It copies each full bit. When the sizes differ, one bit becomes several, or several fall on one. One minute is an effective minimum time between updates. Tables must be large enough, and ideally a leaf's table is less than 1% dense. | History. WORDHASH, revision 85162, section *The Aggregate or Superset Table*. |
| H10 | Before it sends a query to a connection that has given a table, a node looks up its words and URNs. It sends the query if a URN is found or if at least two thirds of the words are, and otherwise drops it. Phrases count as words, and excluded words do not count. | History. WORDHASH, revision 85162, section *Query Filtering*. |
| H11 | `/QHT` should be sent when the local or aggregate table has changed. A hub that receives it should patch the table of the connection on which it arrived. If the connection is to a leaf, it should also update its aggregate table and queue an update of that table for neighbouring hubs. | History. QHT, revision 2899, sections *Sending* and *Receiving*. |

## Related pages

[Searching through hubs](search.md) covers the query that a hub compares with the tables. [The word hash of query hash tables](word-hash.md) gives the function and its test vectors. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
