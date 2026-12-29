# Names inside a ping and a pong

A ping, `/PI`, and a pong, `/PO`, can carry child packets. This page covers the children that the wiki pages *PI* and *PO* list, and the children that two functions of GnucDNA write, `CG2Protocol::Encode_PI` and `CG2Protocol::Encode_PO`. Other writers can add these names or others. The bytes of a ping and a pong with an empty body are on [another page](../specifications/framing.md).

## Names

| Path | Payload | From |
|---|---|---|
| /PI/CR | One byte, 0 or 1 | W1 |
| /PI/IDENT | Four bytes | W2 |
| /PI/RELAY | Empty | H1, W3 |
| /PI/TFW | Empty | W4, W5 |
| /PI/UDP | An address and a port | H1, W6, W7 |
| /PO/CA | One byte, 0 or 1 | W8 |
| /PO/CH | One to five addresses, each with a port | W9 |
| /PO/RELAY | Empty | H2, W10 |

In the wiki, a node adds `/PI/UDP` to a ping to request a relayed ping, `/PI/RELAY` marks a ping that was relayed for another node, and `/PO/RELAY` marks a pong that answers a relayed ping (H1, H2). The wiki pages do not hold the other five names (H3). For those, this page records what the cited code writes.

## What the inspected writers put in them

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W1 | /PI/CR | GnucDNA | One byte: 1 when the field `HubMode` is set, 0 otherwise | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PI`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W2 | /PI/IDENT | GnucDNA | Four bytes: the 32-bit field `Ident`, copied as it is in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PI`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W3 | /PI/RELAY | GnucDNA | Empty | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PI`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W4 | /PI/TFW | GnucDNA | Empty | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PI`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W5 | /PI/TFW | Quazaa | Empty | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendStartups`. Encoder: `Quazaa/NetworkCore/g2packet.cpp`, `G2Packet::writePacket` |
| W6 | /PI/UDP | GnucDNA | Six bytes: an IPv4 address, then the first two bytes of the port field, both copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PI`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W7 | /PI/UDP | Quazaa | Six bytes for an IPv4 address: the address, then a little-endian port | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendStartups`. Encoder: `Quazaa/NetworkCore/g2packet.h`, `G2Packet::writeHostAddress` |
| W8 | /PO/CA | GnucDNA | One byte: 1 when the field `SpaceAvailable` is set, 0 otherwise | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PO`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W9 | /PO/CH | GnucDNA | Six bytes for each entry of the list `Cached`, up to five entries: an IPv4 address, then the first two bytes of the port field, both copied as they are in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PO`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W10 | /PO/RELAY | GnucDNA | Empty | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_PO`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |

- **Conditions in GnucDNA.** Each child depends on a field of the structure that the writer receives, `G2_PI` or `G2_PO` in `G2Packets.h`. `CR` needs `ConnectRequest`, `IDENT` a value of `Ident` other than zero, `RELAY` the field `Relay`, `TFW` the field `TestFirewall`, and `UDP` an address other than zero in `UdpAddress`. `CA` needs `ConnectAck`, and `CH` at least one entry in `Cached`.
- **Condition in Quazaa.** The cited writer checks `Network.isListening()`.

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the child or that the network carries it. All the rows are about writing.

## Examples

The bytes are synthetic: they are not the output of a client. The address `192.0.2.1` is reserved for documentation, and the port is 6346, little-endian. Each packet that is not empty has a length field of one byte. The empty child `RELAY` omits the field, as in [framing#F2](../specifications/framing.md#the-bytes-of-an-empty-ping-and-pong).

| ID | Children | Bytes |
|---|---|---|
| V1 | /PI/UDP | `4C 0B 50 49 50 06 55 44 50 C0 00 02 01 CA 18` |
| V2 | /PI/UDP, /PI/RELAY | `4C 11 50 49 50 06 55 44 50 C0 00 02 01 CA 18 20 52 45 4C 41 59` |

The [fixtures](../tests/ping-pong.json) hold the same bytes with their decoded trees, and `tools/check.py` decodes them.

## In the wiki

- **H1.** The page *PI* lists two children of `/PI`. `/PI/UDP` contains an endpoint address, and a node adds it to request a relayed, "two hop" ping. `/PI/RELAY` has no payload, and marks a ping that was relayed for a third party (source PI, revision 85126, sections *Children*, */PI/RELAY* and */PI/UDP*).
- **H2.** The page *PO* lists one child of `/PO`. `/PO/RELAY` has no payload, and marks a pong sent in response to a relayed ping (source PO, revision 2889, sections *Children* and */PO/RELAY*).
- **H3.** The page *PI* does not hold the names `CR`, `IDENT` and `TFW`, and the page *PO* does not hold the names `CA` and `CH` (sources PI and PO, every revision in the 2023 export).

## Related pages

[Direct TCP ping and pong](../specifications/framing.md) covers the empty forms and records a client run. The [root packets](packets.md) page lists the root names that the wiki lists. The [source catalogue](../sources.md) identifies the clients, the wiki pages and the export.
