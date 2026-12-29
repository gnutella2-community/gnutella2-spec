# The structure of a packet

This page covers how the bytes of one packet are laid out. A packet has a header and can have a body, which holds other packets, called its children, a payload, or both. The layout comes from the wiki (H1 to H5). The inspected gtk-gnutella serializer writes packets of this layout (S1 to S3).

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

The body is everything after the name: the children, the zero byte and the payload. The length field gives its size and does not count the header (H3, S2). When a packet has no body, a writer can leave out the length field (H1).

## The control byte

| Bits | What they store |
|---|---|
| 7 and 6 | The number of bytes in the length field |
| 5 to 3 | One less than the number of bytes in the name |
| 2 | The compound flag |
| 1 | The byte-order flag (H2) |
| 0 | Reserved |

- **Compound flag.** A writer sets it when the packet holds children (H3, S1). The next point gives one more case.
- **Never zero.** A control byte is never zero. If no flag were set, a packet with no body, no length field and a name of one byte would have a control byte of zero. A writer can set the compound flag on that packet (H5), as the gtk-gnutella serializer does (S3).

## Children and payload

A writer puts the children before the payload. When a payload follows the children, the writer ends them with a zero byte. It may also write that byte when no payload follows (H4).

## Examples

The bytes are synthetic: they are not the output of a client. X and A are invented names. In `/X/A`, the slash separates the name of the packet from the name of its child. Each example has the form that S1 to S3 describe.

| ID | Packet | Bytes |
|---|---|---|
| V1 | `/A` with a payload | `40 02 41 01 02` |
| V2 | `/X` with the child `/X/A` | `44 05 58 40 02 41 01 02` |
| V3 | `/X` with the child `/X/A` and a payload | `44 08 58 40 02 41 01 02 00 03 04` |
| V4 | `/A` with no body | `04 41` |

These are the parts of V3:

| Bytes | Part |
|---|---|
| `44` | Control byte: one length byte, a name of one byte, the compound flag |
| `08` | Length field: the body has eight bytes |
| `58` | Name: X |
| `40 02 41 01 02` | Child: `/X/A`, with the same bytes as V1 |
| `00` | Zero byte: the end of the children |
| `03 04` | Payload |

The [fixtures](../tests/packet-structure.json) hold the same bytes with the names and payloads. `tools/check.py` builds the bytes from the names and payloads and compares them with the fixtures and the page.

## What the gtk-gnutella serializer writes

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | For a packet with children, the function sets the compound flag and writes the children, then the payload. When there is a payload, it writes one zero byte between them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |
| S2 | For a packet with a body, the function writes the size of the body, the zero byte included when there is one, in one to three bytes, little-endian. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |
| S3 | For a packet with no body and a name of one byte, the function sets the compound flag and writes no length field. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing. |

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent such a packet or that the network carries it. On the ping and pong page, [E1 to E3](framing.md#what-the-inspected-writers-produce) describe the length field that the inspected writers of three clients write.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A packet starts with a control byte. The length field, the name, the children and the payload follow. The length field has zero to three bytes and the name one to eight. The header has two to twelve bytes. The framing overview says one or more length bytes. The section on the control byte allows none for a packet with no children and no payload. | History. FRAME, revision 1636, sections *Framing*, *The Control Byte*, *The Length Field* and *The Type Name Field*. |
| H2 | The control byte stores the size of the length field in two bits and the size of the name, less one, in three bits. The other three bits are a compound flag, a byte-order flag and a reserved bit. When the byte-order flag is set, multi-byte values, the length in the header included, are big-endian. | History. FRAME, revision 1636, section *The Control Byte*. |
| H3 | The compound flag is set when a packet contains children. The length counts the children and the payload, and does not count the header. | History. FRAME, revision 1636, sections *The Control Byte*, *The Length Field* and *Child Packets*. |
| H4 | The children come before the payload. A zero byte ends the children when a payload follows. A writer may also write it when no payload follows. | History. FRAME, revision 1636, section *Child Packets*. |
| H5 | The control byte is never zero. On a packet of zero length whose name has one byte, a writer can set the compound flag, so that the control byte is not zero when the length field is left out. | History. FRAME, revision 1636, sections *The Control Byte* and *Notes on the Control Byte*. |

## Related pages

[Direct TCP ping and pong](framing.md) gives the bytes of two small packets and what clients do with them. The [root packets](../identifiers/packets.md) page lists the root names that the wiki lists. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) identifies the wiki page and the client.
