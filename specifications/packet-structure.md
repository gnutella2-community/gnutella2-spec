# The structure of a packet

This page covers how the bytes of one packet are laid out. A packet has a header and can have a body, which holds other packets, called its children, a payload, or both. The layout and the steps to read it come from the wiki (H1 to H9). The inspected gtk-gnutella serializer writes packets of this layout (S1 to S3).

## Layout

The parts follow one another in this order. The first three are the header, which has two to twelve bytes (H1).

| Part | Size in bytes | What it holds |
|---|---|---|
| Control byte | 1 | The sizes of the length field and of the name, and flags |
| Length field | 0 to 3 | The size of the body |
| Name | 1 to 8 | The name of the packet |
| Children | Varies | Zero or more packets |
| Zero byte | 0 or 1 | The end of the children |
| Payload | Varies | The data of the packet |

The body is everything after the name: the children, the zero byte and the payload. The length field gives its size and does not count the header (H3, S2). It is an integer in the [byte order](data-types.md#integers-and-times) of the outermost packet (H2, [data-types#H1](data-types.md#what-the-wiki-says)). When a packet has no body, a writer can leave out the length field (H1).

## The control byte

| Bits | What they store |
|---|---|
| 7 and 6 | The number of bytes in the length field |
| 5 to 3 | One less than the number of bytes in the name |
| 2 | The compound flag |
| 1 | The byte-order flag (H2) |
| 0 | Reserved |

- **Compound flag.** A writer sets it when the packet holds children (H3, S1). It can also be set on a packet with no body, as in the next point and in [framing#E5](framing.md#what-the-inspected-writers-produce).
- **Never zero.** A control byte is never zero. If no flag were set, a packet with no body, no length field and a name of one byte would have a control byte of zero. A writer can set the compound flag on that packet (H5), as the gtk-gnutella serializer does (S3).
- **Byte-order flag.** Leave it clear, and write the integers little-endian, apart from [a few numbers with an order of their own](data-types.md#integers-and-times). The wiki allows both orders (H2), but two inspected clients, gtk-gnutella and GnucDNA, do not take a packet with the flag set (R1, R2).

## Children and payload

A writer puts the children before the payload. When a payload follows the children, the writer ends them with a zero byte. It may also write that byte when no payload follows (H4).

## Reading a packet

1. Read the control byte. It gives the size of the length field, the size of the name and the flags.
2. Read the length field, then the name. The body is as many bytes as the length says. Without a length field, or with a length of zero, the packet has no body. It then has no children and no payload, and the compound flag is ignored (H7).
3. If the packet has a body and the compound flag is clear, the whole body is the payload.
4. If the packet has a body and the compound flag is set, the body starts with a child. Read the children one after another, each from step 1. After each child, look at where the next one would start. If the body ends there, there is no payload. If there is a zero byte in the place of a control byte, what follows it is the payload (H7). A zero byte inside a child does not end the children of this packet.

These rules make a reader work with packets that it does not know in full:

- **Test the compound flag of every packet.** Any packet can have children, also one that has none in its description (H8).
- **Skip a child that you do not know.** Its length says where it ends, so you need not read what is in it (H8).
- **Compare the whole path of a name.** Names are case-sensitive, and a name belongs to its parent: `/X/A` and `/Y/A` are different packets (H6).
- **Pass on the bytes that you received.** When a node processes a packet and also forwards it, it forwards the original and not a packet that it builds again. The parts that it does not know then stay in it (H9). The page about a packet says when a node changes something, such as the hop count of a [query hit](query-hit.md#the-payload).

## Examples

The bytes are synthetic: they are not the output of a client. X, A, B and C are invented names. In `/X/A`, the slash separates the name of the packet from the name of its child. V1 to V5 have the form that S1 to S3 describe.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/A` with a payload | `40 02 41 01 02` |
| V2 | `/X` with the child `/X/A` | `44 05 58 40 02 41 01 02` |
| V3 | `/X` with the child `/X/A` and a payload | `44 08 58 40 02 41 01 02 00 03 04` |
| V4 | `/A` with no body | `04 41` |
| V5 | `/X` with the children `/X/B` and `/X/A`. `/X/B` has the child `/X/B/C` and a payload | `44 0E 58 44 06 42 40 01 43 05 00 06 40 02 41 01 02` |
| V6 | The header of `/A` with a payload of 300 bytes | `80 2C 01 41` |

These are the parts of V3:

| Bytes | Part |
|---|---|
| `44` | Control byte: one length byte, a name of one byte, the compound flag |
| `08` | Length field: the body has eight bytes |
| `58` | Name: X |
| `40 02 41 01 02` | Child: `/X/A`, with the same bytes as V1 |
| `00` | Zero byte: the end of the children |
| `03 04` | Payload |

In V5, take a reader that knows `/X/A` and not `/X/B`. It reads the header `44 06 42` of the first child and skips the six bytes of its body. The next byte, `40`, starts `/X/A`.

In V6, the length needs two bytes. `2C 01` is 300 in little-endian order.

The [fixtures](../tests/packet-structure.json) hold the same bytes with the names and payloads, and for V6 the size of the payload. `tools/check.py` builds the bytes from the names and payloads and compares them with the fixtures and the page.

## What the gtk-gnutella serializer writes

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | For a packet with children, the function sets the compound flag and writes the children, then the payload. When there is a payload, it writes one zero byte between them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |
| S2 | For a packet with a body, the function writes the size of the body, the zero byte included when there is one, in one to three bytes, little-endian. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |
| S3 | For a packet with no body and a name of one byte, the function sets the compound flag and writes no length field. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent such a packet or that the network carries it. The claims [framing#E1 to E3](framing.md#what-the-inspected-writers-produce) describe the length field that the inspected writers of three clients write.

## What four clients do with the byte-order flag

| ID | Claim | Kind and evidence |
|---|---|---|
| R1 | gtk-gnutella does not take a packet with the byte-order flag set. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_deserialize`, `g2_frame_whole_length`. Reading. |
| R2 | GnucDNA does not take a packet with the byte-order flag set. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::ReadNextPacket`. Reading. |
| R3 | When Shareaza receives a packet, it takes the byte order from the flag, and reads the length and the integers of 16 and 32 bits in that order. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Packet.cpp`, `CG2Packet::New`; `shareaza/Packet.h`, `CPacket::ReadShortBE`, `CPacket::ReadLongBE`. Reading. |
| W1 | Shareaza creates a new packet with the flag clear. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Packet.cpp`, `CG2Packet::CG2Packet`, `CG2Packet::Reset`. Writing. |
| W2 | g2cd creates `/LNI` in the byte order of the machine. On a big-endian machine it sets the flag. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Packet.c`, `g2_packet_add_LNI`; `G2PacketSerializer.c`, `create_control_byte`. Writing. |

Each row says what the cited code does at the catalogued commit. It does not say that a release did so or that the network carries such a packet.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A packet starts with a control byte. The length field, the name, the children and the payload follow. The length field has zero to three bytes and the name one to eight. The header has two to twelve bytes. The framing overview says one or more length bytes. The section on the control byte allows none for a packet with no children and no payload. | History. FRAME, revision 1636, sections *Framing*, *The Control Byte*, *The Length Field* and *The Type Name Field*. |
| H2 | The control byte stores the size of the length field in two bits and the size of the name, less one, in three bits. The other three bits are a compound flag, a byte-order flag and a reserved bit. When the byte-order flag is set, multi-byte values, the length in the header included, are big-endian. | History. FRAME, revision 1636, section *The Control Byte*. |
| H3 | The compound flag is set when a packet contains children. The length counts the children and the payload, and does not count the header. | History. FRAME, revision 1636, sections *The Control Byte*, *The Length Field* and *Child Packets*. |
| H4 | The children come before the payload. A zero byte ends the children when a payload follows. A writer may also write it when no payload follows. | History. FRAME, revision 1636, section *Child Packets*. |
| H5 | The control byte is never zero. On a packet of zero length whose name has one byte, a writer can set the compound flag, so that the control byte is not zero when the length field is left out. | History. FRAME, revision 1636, sections *The Control Byte* and *Notes on the Control Byte*. |
| H6 | A name is case-sensitive, has one to eight bytes and none of them is zero. It has a meaning only in its parent or, for a root packet, in the context where the packet travels, such as a TCP stream. Two packets have the same type only if their full names are equal. | History. FRAME, revision 1636, section *Namespace Considerations*. |
| H7 | When the compound flag is set and the packet is not of zero length, there is at least one child. The children end at a zero control byte, or at the end of their parent, which then has no payload. On a packet of zero length the flag is ignored. | History. FRAME, revision 1636, sections *The Control Byte*, *Child Packets* and *Payload*. |
| H8 | A reader must test the compound flag of every packet, because any packet can be extended with children in the future. A reader that is not interested in the children can skip them without reading into them. | History. FRAME, revision 1636, section *Notes on the Control Byte*. |
| H9 | When a packet must be processed and also forwarded, the original must be forwarded and not a packet made again. This keeps encodings and extensions that the node does not support. | History. DATATYPES, revision 85128, section *Strings*. |

## Related pages

[Common data types](data-types.md) gives the bytes of the values in a payload. [Ping and pong](framing.md) gives the bytes of two small packets and what clients do with them. The page [root packets and names](../identifiers/packets.md) lists the root names that the wiki lists. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) identifies the wiki pages and the clients.
