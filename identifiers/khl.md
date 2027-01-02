# Names inside a /KHL

This page covers child packets of `/KHL` that the wiki page *KHL* lists. It gives the payload of each, and what three functions write there: `CG2Protocol::Encode_KHL` in GnucDNA, `CNeighboursG2::dispatchKHL` in Quazaa and `CG2Neighbour::CreateKHLPacket` in Shareaza. [Keeping neighbours informed](../specifications/neighbour-information.md) says what the packet is for and when to send it. Other writers can add these names or others.

## Names

The second column gives the heading of the child's section in the wiki.

| Path | Wiki heading | Payload | From |
|---|---|---|---|
| /KHL/CH | Cached Hub | A node address, then the time when the hub was last seen, in four bytes | H3, W1, W2, W15 |
| /KHL/CH/GU | GUID | 16 bytes | H4, W3 |
| /KHL/CH/HS | Hub Status | Two 16-bit integers: the leaf count, then its maximum | H4, W4 |
| /KHL/CH/LS | Library Statistics | Two 32-bit integers: the number of files, then their size in KB, in the libraries of the hub and its connected leaves | H4, W5 |
| /KHL/CH/V | Vendor Code | Four bytes: a [vendor code](vendors.md) | H4, W6, W16 |
| /KHL/NH | Neighbouring Hub | A node address | H3, W7, W8, W17 |
| /KHL/NH/GU | GUID | 16 bytes | H4, W9 |
| /KHL/NH/HS | Hub Status | Two 16-bit integers: the leaf count, then its maximum | H4, W10, W18 |
| /KHL/NH/LS | Library Statistics | Two 32-bit integers: the number of files, then their size in KB, in the libraries of the hub and its connected leaves | H4, W11 |
| /KHL/NH/V | Vendor Code | Four bytes: a [vendor code](vendors.md) | H4, W12, W19 |
| /KHL/TS | Timestamp | A UNIX time of four bytes | H2, W13, W14, W20 |

## What the inspected writers put in them

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W1 | /KHL/CH | GnucDNA | Ten bytes for each entry of the list `Cached`: an IPv4 address, the first two bytes of the port field, then the 32-bit field `LastSeen`, all copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W2 | /KHL/CH | Quazaa | Ten bytes for an IPv4 address: the address in network byte order, a little-endian port, then the 32-bit field `m_tTimestamp`, little-endian. 22 bytes for an IPv6 address, which takes 16 bytes in place of four | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::dispatchKHL`. Encoder: `Quazaa/NetworkCore/g2packet.h`, `G2Packet::writeHostAddress` and `G2Packet::writeIntLE` |
| W3 | /KHL/CH/GU | GnucDNA | 16 bytes: the field `NodeID`, copied as it is in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W4 | /KHL/CH/HS | GnucDNA | Four bytes: the 16-bit fields `LeafCount` and `LeafMax`, copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W5 | /KHL/CH/LS | GnucDNA | Eight bytes: the 32-bit fields `LibraryCount` and `LibrarySizeKB`, copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W6 | /KHL/CH/V | GnucDNA | Four bytes: the field `Vendor` | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W7 | /KHL/NH | GnucDNA | Six bytes for each entry of the list `Neighbours`: an IPv4 address, then the first two bytes of the port field, both copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W8 | /KHL/NH | Quazaa | Six bytes for an IPv4 address: the address in network byte order, then a little-endian port. 18 bytes for an IPv6 address, which takes 16 bytes in place of four | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::dispatchKHL`. Encoder: `Quazaa/NetworkCore/g2packet.h`, `G2Packet::writeHostAddress` |
| W9 | /KHL/NH/GU | GnucDNA | 16 bytes: the field `NodeID`, copied as it is in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W10 | /KHL/NH/HS | GnucDNA | Four bytes: the 16-bit fields `LeafCount` and `LeafMax`, copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W11 | /KHL/NH/LS | GnucDNA | Eight bytes: the 32-bit fields `LibraryCount` and `LibrarySizeKB`, copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W12 | /KHL/NH/V | GnucDNA | Four bytes: the field `Vendor` | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W13 | /KHL/TS | GnucDNA | Four bytes: the 32-bit field `RefTime`, copied as it is in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_KHL`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W14 | /KHL/TS | Quazaa | Four bytes: the time that `common::getTNowUTC` returns, little-endian | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/neighboursg2.cpp`, `CNeighboursG2::dispatchKHL`. Encoder: `Quazaa/NetworkCore/g2packet.h`, `G2Packet::writeIntLE` |
| W15 | /KHL/CH | Shareaza | Ten bytes for an IPv4 address: the address in network byte order, a little-endian port, then the time when the hub was last seen, little-endian | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/Packet.h`, `CPacket::WriteLongLE` and `CPacket::WriteShortBE` and `CPacket::WriteLongBE` |
| W16 | /KHL/CH/V | Shareaza | Four bytes: the vendor code of the hub, when Shareaza knows it | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/G2Packet.cpp`, `CG2Packet::WriteString` |
| W17 | /KHL/NH | Shareaza | Six bytes for an IPv4 address: the address in network byte order, then a little-endian port | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/Packet.h`, `CPacket::WriteLongLE` and `CPacket::WriteShortBE` |
| W18 | /KHL/NH/HS | Shareaza | Four bytes: the leaf count, then its maximum, both little-endian | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/Packet.h`, `CPacket::WriteShortBE` |
| W19 | /KHL/NH/V | Shareaza | Four bytes: the vendor code of the hub, when Shareaza knows it | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/G2Packet.cpp`, `CG2Packet::WriteString` |
| W20 | /KHL/TS | Shareaza | Four bytes: the time that `time` returns, little-endian | SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateKHLPacket`. Encoder: `shareaza/Packet.h`, `CPacket::WriteLongBE` |

- **Conditions in GnucDNA.** The writer receives the structure `G2_KHL`, whose two lists hold entries of the type `G2NodeInfo`. `G2Packets.h` declares both types. The writer adds `TS` when `RefTime` is not zero, one `NH` for each entry of `Neighbours` and one `CH` for each entry of `Cached`. Under each `NH` and each `CH` it writes `GU`, `V`, `LS` and `HS` without a further test.
- **Conditions in Quazaa.** The writer returns at once when `m_nHubsConnectedG2` and `m_nLeavesConnectedG2` are both zero. Otherwise it writes `TS`. It writes one `NH` for each neighbour with the protocol `dpG2`, the state `nsConnected` and the type `G2_HUB`. It writes one `CH` for each host of `hostCache` whose `m_nFailures` is zero and whose `m_tTimestamp` has an age below the setting `Gnutella2.HostCurrent`, up to the number in the setting `Gnutella2.KHLHubCount`.
- **Conditions in Shareaza.** The writer always writes `TS`. It writes an `NH` for neighbouring hubs, but not for the neighbour that it writes to. It writes up to 50 `CH` by default, the number in the setting `Gnutella2.KHLHubCount` (`shareaza/Settings.cpp`, `CSettings::Load`). A `CH` of Shareaza can also hold the child `QK`, of four bytes, which the wiki page does not list.

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the child or that the network carries it. All the rows are about writing.

## Examples

The bytes are synthetic: they are not the output of a client. Each row holds one child, with a length field of one byte. The address `192.0.2.1` is reserved for documentation, and the port is 6346. The time in V1 is 1767225600, which is 2026-01-01 00:00:00 UTC. The time in V3 is 1767225300, which is 2025-12-31 23:55:00 UTC. The port and the times are little-endian.

| ID | Child | Bytes |
|---|---|---|
| V1 | /KHL/TS | `48 04 54 53 00 B9 55 69` |
| V2 | /KHL/NH | `48 06 4E 48 C0 00 02 01 CA 18` |
| V3 | /KHL/CH | `48 0A 43 48 C0 00 02 01 CA 18 D4 B7 55 69` |

The [fixtures](../tests/khl.json) hold the same bytes with their decoded names and payloads, and `tools/check.py` decodes them.

## In the wiki

- **H1.** The page says that `/KHL` should be sent through TCP links at regular intervals. It suggests one minute for busy links, and says that leaves may send to hubs less often (source KHL, revision 2895, section *Sending*).
- **H2.** `/KHL/TS` holds the current UNIX time of the sender, in 32 bits (source KHL, revision 2895, section */KHL/TS*).
- **H3.** `/KHL/NH` holds the node address of the hub. `/KHL/CH` holds the node address of the hub, followed by the time when the hub was last seen, in 32 bits (source KHL, revision 2895, sections */KHL/NH* and */KHL/CH*).
- **H4.** `/KHL/NH` and `/KHL/CH` can each hold `GU`, `V`, `LS` and `HS`. `GU` holds 16 bytes. `V` holds a vendor code of four bytes. `LS` holds two 32-bit integers, for the files and the KB in the hub's own library and the libraries of its connected leaves. `HS` holds two 16-bit integers, for leaves and their maximum (source KHL, revision 2895, the sections of these children under */KHL/NH* and */KHL/CH*).

## Related pages

[Asking a hub for other hubs](../specifications/hub-list-request.md) covers the request `/KHLR` and its answer `/KHLA`. The entries `NH` and `CH` of a `/KHLA` have the same form as those of a `/KHL`. The page [root packets and names](packets.md) lists the root names that the wiki lists. [The structure of a packet](../specifications/packet-structure.md) explains the control byte and the length field. The [source catalogue](../sources.md) identifies the clients, the wiki page and the export.
