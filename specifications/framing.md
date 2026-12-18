# Direct TCP ping and pong

**Status.** Working description. The byte examples are synthetic. The source claims come from reading three clients at pinned commits on 18 December 2026. One client run is recorded, for one pair of builds in one pair of roles: see [P2](#p1-and-p2--what-to-observe).

This page covers the packets `/PI` and `/PO` with an empty body, and one compound example. Each claim has an identifier that other pages cite as `framing#F2`. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) lists the historical pages and the client repositories.

## F1 · Reading the historical description

| ID | Claim | Kind and evidence |
|---|---|---|
| F1 | The historical page states two things. Its framing overview says that the control byte is followed by one or more length octets. Its control-byte section says that the number of length octets can be zero for a packet of zero length, and its notes call that compact form desirable. | History. FRAME, revision 1636, sections *Framing*, *The Control Byte*, *The Length Field* and *Notes on the Control Byte*. |

For an empty body the control byte can therefore indicate zero length octets. With a two-byte name, the following two forms give the same decoded packet.

| Claim | Length field | Name | Synthetic bytes |
|---|---|---|---|
| F2 | Omitted | /PI | `08 50 49` |
| F2 | Omitted | /PO | `08 50 4F` |
| F3 | One zero octet | /PI | `48 00 50 49` |
| F3 | One zero octet | /PO | `48 00 50 4F` |

The upper two bits of the control byte store the number of length octets. Bits 5 through 3 store one less than the name length. The two forms preserve the same name and empty body. Keep the original bytes with the decoded tree to distinguish the forms.

## E1 to E3 · What the inspected writers produce

Each claim applies only when the cited path is reached. A source reading does not show what a client sends on the network.

| ID | Claim | Kind and evidence |
|---|---|---|
| E1 | The Shareaza writers use one to three length octets. For the empty examples they encode one zero octet, as in F3. | Source. SHAREAZA, commit `82d9562582bbec055311691d4fa8d960382b7e49`, `shareaza/G2Packet.cpp`, `CG2Packet::ToBuffer` for a root packet and `CG2Packet::WritePacket` for a child. Writing, with the byte-order flag clear. |
| E2 | The gtk-gnutella serializer omits the length field for these empty examples, as in F2. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/frame.c`, `g2_frame_recursive_serialize`. Writing, with the byte-order flag clear. |
| E3 | g2cd sets the number of length octets to zero when the size is zero. With the byte-order flag clear this yields F2 for the examples. When the packet is marked big-endian, the control byte also carries the byte-order flag. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2PacketSerializer.c`, `g2_packet_serialize_prep_internal` for the number of length octets and `create_control_byte` for the control byte. Writing. |

Between them, the inspected writers produce both forms under the stated conditions. The Shareaza writers produce F3, and the gtk-gnutella and g2cd writers produce F2. F2 and F3 have different bytes and identical decoded trees for each name.

## D1 · What the inspected readers accept

| ID | Claim | Kind and evidence |
|---|---|---|
| D1 | The cited readers derive the number of length octets from the control byte and accommodate both zero and one length octet in the inspected paths, for packets with the byte-order flag clear. The Shareaza observation covers child packets only. | Source, at the commits of E1 to E3. Reading. SHAREAZA `CG2Packet::ReadPacket` in `shareaza/G2Packet.cpp`, for a child packet. GTKG `g2_frame_recursive_deserialize` and `g2_frame_whole_length` in `src/core/g2/frame.c`. G2CD `check_control_byte_p` and `read_length_p` in `G2PacketSerializer.c`, reached through `g2_packet_extract_from_stream` and `g2_packet_decode`. |

## F4 and E4 · A compound example

| ID | Claim | Kind and evidence |
|---|---|---|
| F4 | `44 07 58 40 04 41 00 00 00 00` represents `/X` with one child `/X/A`. | Synthetic. The parent body spans seven bytes. The child has a one-byte name and four payload octets. It ends at the parent boundary. |
| E4 | The three writers of E1 to E3 are expected to produce the F4 bytes for the same constructed tree, with the byte-order flag clear. | Inferred from the maintainer's reading of compound framing and termination rules. No writer has been run on this tree. F4 specifies one example, without requiring identical output from every encoder. |

The seven bytes in the parent body contain the complete child. The four final zeros form the child's payload. The parent has no payload.

The path is `/X/A`. This notation follows FRAME. X and A are fixture names with no assigned semantics here. They are outside the [historical root inventory](../identifiers/packets.md). The four payload octets exercise the length field independently of the direct exchange.

The [fixtures](../tests/framing.json) hold all five byte strings with their decoded trees. `tools/check.py` decodes them and checks both properties of F2 and F3. Its result describes the fixtures only.

## P1 and P2 · What to observe

| ID | Claim | Kind and evidence |
|---|---|---|
| P1 | The wiki describes a direct ping and its answer. | History. PI, revision 85126, and PO, revision 2889. |
| P2 | Does the initiating build send an empty ping on an established direct TCP connection, and in which form? In which form does the responding build answer? | Run, for one pair of builds. The empty pings that [run 1](../tests/run-1.md) records were sent by Shareaza 2.7.11.10 as a hub, in form F3. The empty pongs it records were sent by gtk-gnutella 1.3.2 as a leaf, in form F2. Other builds, roles and directions are open. |

A run can establish which form each endpoint actually emits for its role. Record the request and the response independently using the [run sheet](../tests/run.md). One exchange shows one endpoint sending a ping and the other answering. Scope conclusions to the observed builds, roles and conditions.

## Open questions

- Which form a client sends is known only for what run 1 records: one build of Shareaza as a hub sending pings, and one build of gtk-gnutella as a leaf sending pongs. No other build, role or direction has been run, and no build of g2cd.
- E4 is a prediction. No writer has been run on the F4 tree.
