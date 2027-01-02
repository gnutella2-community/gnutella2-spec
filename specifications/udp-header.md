# The header of a UDP datagram

Gnutella2 puts a header of eight bytes before the packets that it sends over UDP. With it, a sender can split a packet into parts, compress it, and ask the receiver to acknowledge each part. The wiki uses UDP for small amounts of data sent once or irregularly, and TCP for larger amounts or a regular exchange (H8). This page covers the header, the acknowledgement and the rules for the parts. The layout comes from the wiki (H1 to H8), and four inspected writers use it (W1 to W5).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading four clients at pinned commits on 29 and 30 December 2026. No run is recorded.

## Layout

| Bytes | Field | What it holds |
|---|---|---|
| 0 to 2 | Tag | The ASCII letters `GND` |
| 3 | Flags | See [the flags](#the-flags) |
| 4 and 5 | Sequence | A number that the sender chooses for the packet. All parts of the packet have the same one |
| 6 | Part | The number of this part, from 1 to the count. In an acknowledgement, the number of the part that it acknowledges |
| 7 | Count | The number of parts of the packet. Zero marks an acknowledgement |

In a datagram with a payload, the payload follows the header. It is a packet, as in [the structure of a packet](packet-structure.md), or one part of it. With the flag `01`, it is the compressed packet or one part of that. An acknowledgement ends after the header, unless it has the [extended form](#the-extended-acknowledgement). The byte order of the sequence does not matter (H3). A datagram without the tag is not a Gnutella2 datagram of this kind (H1).

## The flags

The values are hexadecimal. A datagram can have more than one flag: their bits are set in the same byte.

| Value | In a datagram with a payload | In an acknowledgement |
|---|---|---|
| `01` | The payload is compressed | |
| `02` | The sender asks for an acknowledgement | |
| `10` | The sender understands the two flags on the right | All parts up to this one have arrived |
| `20` | | Four more bytes follow the header |

The low four bits are critical: a receiver that does not understand one that is set must discard the datagram. The high four bits are not, and a receiver can ignore them (H2). The flags `10` and `20` come from an extension that Raphael Manfredi of gtk-gnutella proposed on the wiki in 2012 (H7).

## Sending

- **Sequence.** The sender chooses a number that it has not used recently. Consecutive packets need different numbers (H3).
- **Compression.** Software must support compression, and the sender decides for each packet. It compresses the whole packet first and then splits it (H2). When they compress a packet, the inspected writers set the flag `01` in each of its parts (W1, W2, W4, W5). The format is zlib (RFC 1950), which is deflate with a header and a checksum (H2).
- **Size.** Each part has its own header. The wiki recommends an MTU, the largest size of a part, of 500 bytes. A later note on the same page recommends a payload of at most 476 bytes: with this header and the usual 28 bytes for IP and UDP, that makes 512 (H6).
- **Acknowledgement.** An acknowledgement ends the attempts to send the part that it names. A sender that asked for one sends a part again when no acknowledgement arrives in time, and gives up after a limit. The wiki recommends 10 seconds between attempts and 26 seconds in all (H5, H6).

## Receiving

- **Acknowledgement.** When the flag `02` is set, the receiver sends back a header with the same sequence and part, and a count of zero (H4). It does so for a repeated part too (H5).
- **Putting the parts together.** Parts belong to the same packet when they come from the same IP address with the same sequence. When all have arrived, the receiver joins them in the order of their numbers, and then decompresses the result if the flag `01` is set (H2, H5).
- **Repeated parts.** A part can arrive twice, for example when an acknowledgement is lost. The receiver remembers a finished packet for a while, so that it does not process it again. The wiki recommends 30 seconds (H5, H6).

## Examples

The bytes are synthetic: they are not the output of a client. The payload is the packet `/A` of [packet-structure#V1](packet-structure.md#examples), whose name is invented.

| ID | Datagram | Bytes |
|---|---|---|
| V1 | One part, no acknowledgement asked | `47 4E 44 00 00 01 01 01 40 02 41 01 02` |
| V2 | One part, acknowledgement asked | `47 4E 44 02 00 02 01 01 40 02 41 01 02` |
| V3 | The acknowledgement of V2 | `47 4E 44 00 00 02 01 00` |

The [fixtures](../tests/udp-header.json) hold the same bytes with their fields. `tools/check.py` builds the bytes from the fields and compares them with the fixtures and the page.

## The extended acknowledgement

This is the extension of gtk-gnutella (H7, W3). A receiver uses it only when the parts that it received have the flag `10`, and it can still answer in the plain form (H7).

With the flag `10` in an acknowledgement, the part number says that this part and all the parts before it have arrived. When the packet has three parts or more, the flag `10` without `20` also says that no other part has arrived. With the flag `20`, four bytes follow the header:

| Bytes | What they hold |
|---|---|
| 8 | How many parts have arrived so far |
| 9 to 11 | A big-endian number of 24 bits, one for each part. A set bit means that the part is missing |

Bit 0 is the lowest bit of the number. It stands for part 1, or, when the flag `10` is also set, for the part after the one that the header names. The next bits stand for the next parts. When a missing part lies beyond the 24 bits, only the number in byte 8 shows it.

A sender that sets `10` in its parts must handle an acknowledgement with `10`. It can ignore the four bytes that `20` announces. The proposal also asks it to send all the parts before it waits for an acknowledgement, because a receiver can wait a little and acknowledge several parts at once (H7).

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | Shareaza writes the header before each part, with the flags `01` and `02` when they apply. It tries to compress a packet of 45 bytes or more, and keeps the result if it is smaller. By default, the payload of a part has at most 500 bytes. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DatagramPart.cpp`, `CDatagramOut::Create`, `CDatagramOut::GetPacket`; `shareaza/Datagrams.h`, `SGP_HEADER`; `shareaza/Buffer.cpp`, `CBuffer::Deflate`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | gtk-gnutella writes the header before each part, with the flag `10` in each Gnutella2 part, and `01` and `02` when they apply. The payload of a part has at most 476 bytes. It writes the sequence big-endian. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/tx_ut.c`, `ut_frag_create`, `ut_msg_create`, `TX_UT_MTU`; `src/core/udp_reliable.h`, `UDP_RF_IMPROVED_ACKS`; `src/core/nodes.c`, `node_pseudo_enable`. Writing. |
| W3 | gtk-gnutella writes an acknowledgement with the sequence, the part and a count of zero. It sets the flag `10` when the acknowledgement covers all the parts up to that one. In the extended form, it sets the flag `20` and adds the four bytes. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/tx_ut.c`, `ut_send_ack`. Writing. |
| W4 | Quazaa writes the header before each part, with the flags `01` and `02` when they apply. By default, the payload of a part has at most 500 bytes. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/datagramfrags.cpp`, `DatagramOut::create`, `DatagramOut::getPacket`; `Quazaa/NetworkCore/datagrams.h`, `GND_HEADER`; `Quazaa/quazaasettings.cpp`, `CQuazaaSettings::loadSettings`. Writing. |
| W5 | GnucDNA writes the header before each part, with the flags `01` and `02` when they apply. It compresses a packet of more than 64 bytes. The payload of a part has at most 692 bytes. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Datagram.cpp`, `CG2Datagram::SendPacket`; `G2Datagram.h`, `GND_MTU`. Writing. |

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent such a datagram or that the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | The header has eight bytes: three for the tag `GND`, one for the flags, two for the sequence, one for the part and one for the count. A datagram without the tag should not be decoded as one of this layer. UDP uses the same port number as TCP. | History. UDP, revision 71424, sections *UDP* and *Encoding*. |
| H2 | The low four bits of the flags are critical: a datagram with one that the receiver does not understand must be discarded. The high four are not. `01` says that the whole payload is compressed, in the zlib format, before it is split. Support for it is required. `02` asks for an acknowledgement. | History. UDP, revision 71424, section *Encoding*. |
| H3 | The sequence belongs to the sender and does not depend on the receiver. Consecutive packets need different numbers, which need not increase. The parts of a packet have the same one. The byte order does not matter. The sender allocates a number that is unique for a time. | History. UDP, revision 71424, sections *Encoding* and *Transmission Process*. |
| H4 | A count of zero marks an acknowledgement. It has the sequence and the part that it acknowledges. | History. UDP, revision 71424, sections *Encoding* and *Receive Process*. |
| H5 | The receiver acknowledges each part that asks for it. It finds the packet of a part by the IP address of the sender and the sequence, passes the packet on once, when all its parts have arrived, and keeps the finished packet for a while in case parts are sent again. The sender stops sending a part when it is acknowledged, and sends an unacknowledged part again a limited number of times. | History. UDP, revision 71424, sections *Transmission Process* and *Receive Process*. |
| H6 | The recommended values are an MTU of 500 bytes, 10 seconds before a part is sent again, 26 seconds before the sender gives up and 30 seconds before the receiver forgets a packet. A signed note of 2012-09-23 recommends 476 bytes for the payload of a part instead. It counts 28 bytes for the IP and UDP headers and 8 for this one, so that a datagram has at most 512. | History. UDP, revision 71424, section *Parameters*. |
| H7 | A proposal of 2012 by Raphael Manfredi adds the flags `10` and `20`. A sender sets `10` in every part to say that it understands them. Without it, the receiver answers in the plain form. A receiver that sees `10` can still answer in the plain form. It can delay an acknowledgement for a short time to cover several parts, so the sender sends all the parts before it waits. The sender must handle the cumulative form and can ignore the four extra bytes. For a packet of three parts or more, a cumulative acknowledgement alone denies the other parts. Missing parts that do not fit in the 24 bits are left out. The author expects the extension to work with software that follows the earlier specification. | History. UDP, revision 71424, section *Extension Proposal*. |
| H8 | UDP suits small amounts of data sent once or irregularly. TCP suits larger amounts and regular exchanges. | History. UDP, revision 71424, section *Introduction*. |

The page had no extension and no note on 476 bytes in revision 1635 of 2005-05-01.

## Related pages

[Opening a TCP connection](tcp-connection.md) covers the other transport. [The structure of a packet](packet-structure.md) describes the payload. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page and the clients.
