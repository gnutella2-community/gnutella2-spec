# Ping and pong

A ping, `/PI`, asks a node to show that it is there. A pong, `/PO`, is the answer. This page covers the two uses that the wiki gives them, the bytes of a ping and a pong with an empty body, the names that they can carry, and what clients do with them. The uses and three of the names come from the wiki (P1, H1 to H5).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading five clients at pinned commits in December 2026. One client run is recorded, for one pair of builds in one pair of roles: see [P2](#what-a-run-showed).

## A direct ping

A direct ping checks that the other end of a TCP connection is present. When a node has received no valid packet from the other end for some time, it can send a ping. The other end should answer with a pong at once (P1). Neither needs a child, so both can have an empty body. If no pong arrives in time, the node may close the connection (H4).

## A relayed ping

A node can receive UDP from a hub that it is connected to and still not from others, for example because of address translation. A relayed ping tests the second case (H4, H5):

1. The node sends a ping to a hub over their TCP connection. The ping has the child `/PI/UDP`, which holds the address of the node, and no `/PI/RELAY`.
2. The hub should add the child `/PI/RELAY` and forward the ping to all its neighbouring hubs.
3. Each of these hubs should send a pong with the child `/PO/RELAY` over UDP to the address in `/PI/UDP`.
4. If the first node receives such a pong from a node with which it has no TCP connection, it can assume that it receives UDP.

A ping with `/PI/UDP` is for hubs only: it should never be forwarded to a leaf. A ping with `/PI/RELAY` must have `/PI/UDP` too (H5).

## The bytes of an empty ping and pong

[The structure of a packet](packet-structure.md) describes the control byte, the length field and the name. In the examples below, the byte-order flag is clear.

For an empty body the control byte can indicate zero length bytes, although another section of the wiki page says one or more (F1). On a packet with no body, the compound flag is ignored ([packet-structure#H7](packet-structure.md#what-the-wiki-says)). The table gives three forms of an empty ping and two of an empty pong. The forms of each name give the same decoded packet.

| Claim | Length field | Compound flag | Name | Synthetic bytes |
|---|---|---|---|---|
| F2 | Omitted | Clear | /PI | `08 50 49` |
| F2 | Omitted | Clear | /PO | `08 50 4F` |
| F3 | One zero byte | Clear | /PI | `48 00 50 49` |
| F3 | One zero byte | Clear | /PO | `48 00 50 4F` |
| F5 | One zero byte | Set | /PI | `4C 00 50 49` |

The table does not list every possible form. To recognise an empty ping, compare the decoded name and body, not the bytes. Keep the original bytes with the decoded tree to distinguish the forms.

## Names inside a ping and a pong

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

The wiki pages do not hold the names without a claim H1 or H2 in the last column (H3). For those, this page records what the cited code writes. Other writers can add these names or others. [Common data types](data-types.md#node-addresses) gives the form of an address with its port.

## Examples

The bytes are synthetic: they are not the output of a client. The address `192.0.2.1` is reserved for documentation, and the port is 6346, little-endian. Each packet that is not empty has a length field of one byte. The empty child `RELAY` omits the field, as in F2.

| ID | Children | Bytes |
|---|---|---|
| V1 | /PI/UDP | `4C 0B 50 49 50 06 55 44 50 C0 00 02 01 CA 18` |
| V2 | /PI/UDP, /PI/RELAY | `4C 11 50 49 50 06 55 44 50 C0 00 02 01 CA 18 20 52 45 4C 41 59` |

The [fixtures](../tests/ping-pong.json) hold the same bytes with their decoded trees, and `tools/check.py` decodes them.

## What the inspected writers produce

Each claim applies only when the cited path is reached. A source reading does not show what a client sends on the network.

| ID | Claim | Kind and evidence |
|---|---|---|
| E1 | The Shareaza writers use one to three length bytes. For the empty examples they encode one zero byte, as in F3 and F5. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/G2Packet.cpp`, `CG2Packet::ToBuffer` for a root packet and `CG2Packet::WritePacket` for a child. Writing, with the byte-order flag clear. |
| E2 | The gtk-gnutella serializer omits the length field for these empty examples, as in F2. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing, with the byte-order flag clear. |
| E3 | g2cd sets the number of length bytes to zero when the size is zero. With the byte-order flag clear this yields F2 for the examples. When the packet is marked big-endian, the control byte also carries the byte-order flag. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2PacketSerializer.c`, `g2_packet_serialize_prep_internal` for the number of length bytes and `create_control_byte` for the control byte. Writing. |
| E5 | The Shareaza function that sends the first ping on a new TCP connection sets the compound flag when it creates the packet, before it adds any child. Without a child, the ping has the bytes of F5. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::SendStartups`, and `shareaza/G2Packet.cpp`, `CG2Packet::ToBuffer`. Writing. |

Between them, the inspected writers produce the three forms under the stated conditions. The Shareaza writers produce F3, and F5 for the ping of E5 when it has no child. The gtk-gnutella and g2cd writers produce F2.

## What the inspected readers accept

| ID | Claim | Kind and evidence |
|---|---|---|
| D1 | For packets with the byte-order flag clear, the cited readers take the number of length bytes from the control byte, and the inspected paths accommodate both zero and one length byte. The reading of Shareaza covers child packets only. | Source, at the commits of E1 to E3. Reading. SHAREAZA `CG2Packet::ReadPacket` in `shareaza/G2Packet.cpp`, for a child packet. GTKG `g2_frame_recursive_deserialize` and `g2_frame_whole_length` in `src/core/g2/frame.c`. G2CD `check_control_byte_p` and `read_length_p` in `G2PacketSerializer.c`, reached through `g2_packet_extract_from_stream` and `g2_packet_decode`. |

## What the inspected writers put in the children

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

## What a run showed

| ID | Claim | Kind and evidence |
|---|---|---|
| P2 | On one direct TCP connection, Shareaza 2.7.11.10 as a hub sent empty pings in form F3, and gtk-gnutella 1.3.2 as a leaf sent empty pongs in form F2. | Run, for one pair of builds: [run 1](../tests/run-1.md). Other builds, roles and directions are open. |

A run can establish which form each endpoint actually emits for its role. Record the request and the response independently using the [run sheet](../tests/run.md). One exchange shows one endpoint sending a ping and the other answering. Scope conclusions to the observed builds, roles and conditions.

## A compound packet

| ID | Claim | Kind and evidence |
|---|---|---|
| F4 | `44 07 58 40 04 41 00 00 00 00` represents `/X` with one child `/X/A`. | Synthetic. The parent body spans seven bytes. The child has a one-byte name and four payload bytes. It ends at the parent boundary. |
| E4 | The three writers of E1 to E3 are expected to produce the F4 bytes for the same constructed tree, with the byte-order flag clear. | Inferred from the maintainer's reading of compound framing and termination rules. No writer has been run on this tree. F4 specifies one example, without requiring identical output from every encoder. |

The four final zeros are the child's payload. The parent has no payload.

The path is `/X/A`. This notation follows FRAME. X and A are fixture names with no assigned semantics here. They are outside the [inventory of root packets](../identifiers/packets.md). The four payload bytes exercise the length field independently of the direct exchange.

The [fixtures](../tests/framing.json) hold all six byte strings with their decoded trees. `tools/check.py` decodes them and checks the length field and the compound flag of F2, F3 and F5, and that the forms of a name decode to the same tree. Its result describes the fixtures only.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| F1 | The historical page states two things. Its framing overview says that the control byte is followed by one or more length bytes. Its control-byte section says that the number of length bytes can be zero for a packet of zero length, and its notes call that compact form desirable. | History. FRAME, revision 1636, sections *Framing*, *The Control Byte*, *The Length Field* and *Notes on the Control Byte*. |
| P1 | The wiki describes a direct ping and its answer. It says that when one end of a TCP connection has received no valid packet from the other for some time, it can send a ping to check that the other end is present, and that the other end should answer with a pong at once. | History. PI, revision 85126, sections *Sending* and *Receiving*, and PO, revision 2889, section *Sending*. |
| H1 | The page *PI* lists two children of `/PI`. `/PI/UDP` contains an endpoint address, and a node adds it to request a relayed, "two hop" ping. `/PI/RELAY` has no payload, and marks a ping that was relayed for a third party. | History. PI, revision 85126, sections *Children*, */PI/RELAY* and */PI/UDP*. |
| H2 | The page *PO* lists one child of `/PO`. `/PO/RELAY` has no payload, and marks a pong sent in response to a relayed ping. | History. PO, revision 2889, sections *Children* and */PO/RELAY*. |
| H3 | The page *PI* does not hold the names `CR`, `IDENT` and `TFW`, and the page *PO* does not hold the names `CA` and `CH`. | History. PI and PO, every revision in the 2023 export. |
| H4 | A node that gets no pong to a direct ping within a time limit may close the connection. A node can also use pings to test whether it can receive UDP, because address translation often lets UDP through from nodes with which there is a TCP connection. The test therefore needs other nodes. | History. PI, revision 85126, sections */PI* and *Sending*. |
| H5 | A hub that receives a ping with `/PI/UDP` and without `/PI/RELAY` from a TCP neighbour should add `/PI/RELAY` and forward it to all neighbouring hubs. A node that receives a ping with `/PI/RELAY` should send a pong with `/PO/RELAY` over UDP to the address in `/PI/UDP`. Without `/PI/UDP`, that ping is invalid. Leaves should never be forwarded a ping with `/PI/UDP`. A node that receives a pong with `/PO/RELAY` from a node with which it has no TCP connection can assume that it is able to receive UDP. | History. PI, revision 85126, sections *Sending*, *Receiving* and */PI/RELAY*. |

## Open questions

- Which form does a client send outside what run 1 records? P2 covers one pair of builds in one pair of roles. No other build, role or direction has been run, and no build of g2cd.
- Do the three writers produce the F4 bytes? E4 is a prediction.

## Related pages

[Opening a TCP connection](tcp-connection.md) covers what comes before a direct ping. [The header of a UDP datagram](udp-header.md) covers the bytes before a relayed pong. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) identifies the clients, the wiki pages and the export.
