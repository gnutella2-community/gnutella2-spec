# Compressing a TCP connection

A node can compress what it sends over a TCP connection. This page is for the author of a client that does so: what the stream looks like, when to flush it, and how to read it. The two nodes agree on compression in the headers of [the handshake](tcp-connection.md#the-three-blocks).

**Status.** Working description. The rules of the wiki are on the pages that this one links to. The source claims (W1 to W5) come from reading five clients on 30 December 2026, each at a pinned commit. The example is synthetic. No run is recorded.

## Three uses of compression

Gnutella2 uses compression in three places. The inspected writers use the zlib format in each. Each has its own sign and its own extent:

| Where | The sign | What is compressed |
|---|---|---|
| A TCP connection | `Content-Encoding: deflate` from the sender ([tcp-connection#H6](tcp-connection.md#what-the-wiki-says)) | Everything that the sender writes after the handshake, as one stream |
| A UDP datagram | The flag `01` in the header ([udp-header#H2](udp-header.md#what-the-wiki-says)) | One packet, before it is split into parts |
| A `/QHT` patch | The compression byte of the patch ([query-hash-tables#H8](query-hash-tables.md#what-the-wiki-says)) | One patch, before it is divided over packets |

The wiki says not to compress a patch when the TCP connection is compressed ([query-hash-tables#H6](query-hash-tables.md#what-the-wiki-says)). The rest of this page is about the connection.

## The stream

- **Each direction is separate.** A node compresses what it sends only if the other node offered `Accept-Encoding: deflate`. One direction can be compressed and the other not. The wiki advises against compression from a leaf to its hub ([tcp-connection#H6](tcp-connection.md#what-the-wiki-says)).
- **The handshake is not compressed.** The compressed bytes follow the empty line that ends the last block of the same sender. For the node that opened the connection, that is the third block. For the other node it is the second, but it sends packets only after it has read the third ([tcp-connection#H7](tcp-connection.md#what-the-wiki-says)).
- **The format is zlib** ([RFC 1950](https://www.rfc-editor.org/rfc/rfc1950.html)), as for [`deflate` in HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.4.1.2). It is a header of two bytes, then deflate data and, when the stream ends, a checksum. The five inspected writers use it (W1 to W5).
- **There is one stream for the whole connection**, not one for each packet. Keep one compressor for each direction that you compress. The header comes once, at the start. Later packets can refer to the bytes of earlier ones, so the data must be decompressed in order and from the start.

## Sending

The compressor keeps data back to compress it better. Without a flush, the last packets that you wrote can stay in it for as long as you send nothing else. The other node then waits for a reply that you believe you have sent.

Flush the compressor with what zlib calls a sync flush (`Z_SYNC_FLUSH`). It writes out everything that the compressor holds and ends on a whole byte. The stream goes on afterwards, and later packets can still refer to earlier ones. The output of a sync flush ends with `00 00 FF FF`.

For a first client, write all the packets that are ready, flush once, and send the output. If the output buffer is full after a call to zlib's `deflate`, empty it and call again with the same flush value, until a call leaves room in the buffer. The [zlib manual](https://zlib.net/manual.html) describes the calls.

Each flush costs a few bytes and makes compression a little worse. The [five inspected writers](#what-the-inspected-writers-do) decide when to flush by time, by byte counts, or by both, and two of them also flush for certain packets.

## Receiving

1. Keep one decompressor for the connection, from its first byte to its last.
2. Give it the bytes as they arrive from the network, in any amount.
3. Add its output to a buffer of your own.
4. Read [whole packets](packet-structure.md) from that buffer, and keep an incomplete packet there until the rest arrives.

Set a limit on the decompressed data that you hold at one time, as in any program that uses zlib.

The bytes that arrive in one read need not match a flush or a packet. One read can bring half a packet, or several. Do not wait for the end of the stream or for its checksum: both come only when the sender ends the stream.

## Example

A hub compresses what it sends to a leaf, as in [the example of a handshake](tcp-connection.md#the-three-blocks). It sends three packets and flushes after each. The second is [first-search#V2](first-search.md#the-packets) and the third is [first-search#V5](first-search.md#the-packets).

| ID | Packet | Bytes of the packet | Bytes sent | What is sent |
|---|---|---|---|---|
| V1 | `/PI` | 3 | 11 | `78 9C E2 08 F0 04 00 00 00 FF FF` |
| V2 | `/QA` | 49 | 56 | `F2 D1 0D 74 F4 60 09 09 66 D8 19 9A E9 C0 E1 72 CC 38 85 E9 94 84 16 83 03 5B F0 69 86 42 E6 53 12 0C 02 82 42 C2 22 A2 62 E2 12 92 52 D2 32 B2 72 F2 00 00 00 00 FF FF` |
| V3 | `/QH2` | 129 | 117 | `0A A9 09 F4 30 F2 10 70 0F 35 30 34 32 36 31 35 33 B7 B0 B4 B2 B6 B1 B5 B3 F7 60 F3 73 3C C0 C0 C4 7E 4A 82 C3 2D 1C C8 F1 80 98 E5 62 E3 11 20 19 1A E4 57 9C 91 68 C8 E0 E0 E8 E4 EC E2 EA E6 EE E1 E9 E5 ED E3 EB E7 1F 10 18 14 EC C1 EF E2 F7 82 99 81 21 B5 22 31 B7 20 27 55 AF A4 A2 44 20 34 C8 27 80 C9 39 D8 99 89 81 81 11 DD 01 00 00 00 00 FF FF` |

- V1 starts with the zlib header, `78 9C`. V2 and V3 have none, because they belong to the same stream.
- Each ends with `00 00 FF FF`, from the sync flush.
- V1 and V2 are longer than their packets. A small packet gains little or nothing on its own.
- V3 is shorter than its packet. It refers to the GUID of the search, which the stream already carried in V2.

The [fixture](../tests/compression.json) holds the packets and the bytes sent. `tools/check.py` decompresses V1, V2 and V3 with one decompressor, and compares the results with the packets. Another compressor can give other bytes for the same packets.

## What the inspected writers do

These claims state what the code of each client writes at the cited commit. They do not say that a release sent it.

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | Shareaza compresses a connection as one stream in the zlib format. When it writes and at least 200 ms have passed since the compressor last gave output, it turns sync flushes on. They stay on for later writes, until a call to the compressor gives no output. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/Neighbour.cpp`, `CNeighbour::OnWrite`, `Z_TIMER`. Writing. |
| W2 | gtk-gnutella compresses a connection as one stream in the zlib format. It asks for a sync flush when more than 4096 bytes of packets have gone in since the last one. It also starts a timer of 500 ms when it writes, and flushes when the timer ends. More data can put the end off, for about two seconds. If the output before is not sent yet at that moment, the timer runs for another 500 ms. It can also flush at once after a packet that it gives priority, such as the `/PI` that checks a connection. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/tx_deflate.c`, `tx_deflate_init`, `deflate_add`, `deflate_flush`, `deflate_nagle_start`, `deflate_nagle_delay`, `deflate_nagle_timeout`, `tx_deflate_flush`; `src/core/nodes.c`, `NODE_TX_FLUSH`; `src/core/mq_tcp.c`, `mq_tcp_putq`; `src/core/g2/build.c`, `g2_build_alive_ping_once`. Writing. |
| W3 | GnucDNA compresses a connection as one stream in the zlib format. It asks for a sync flush once a second. It also asks for one when more than 4096 bytes of packets have gone in since the last flush of this second kind. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Node.cpp`, `CG2Node::SetConnected`, `CG2Node::FlushSendQueue`, `CG2Node::Timer`; `DnaCore.cpp`, `m_SecTimerID`. Writing. |
| W4 | Quazaa compresses a connection as one stream in the zlib format. When it writes, it asks for a sync flush if more than 250 ms have passed since the last one, or if its total output has passed a threshold. The threshold starts at 4096 bytes and rises by 4096 with each flush, whatever caused it. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/compressedconnection.cpp`, `CCompressedConnection::setupOutputStream`, `CCompressedConnection::deflateOutput`. Writing. |
| W5 | g2cd compresses a connection as one stream in the zlib format. After a write without a flush it starts a timer of 2 seconds. When the timer ends, it starts a write with a sync flush, even without a new packet. The next write after it has queued a `/PO` also has one. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Acceptor.c`, `initiate_g2`; `G2Handler.c`, `handle_socket_io_h`; `gup.c`, `handler_z_flush_timeout`; `G2Packet.c`, `handle_PI`. Writing. |

## Related pages

[Opening a TCP connection](tcp-connection.md) covers the headers that offer and announce compression. [The header of a UDP datagram](udp-header.md) and [telling a hub what a node shares](query-hash-tables.md) cover the other two uses. [Finding hubs and keeping connections](connections.md) says when to ping, and how long clients wait for an answer. [Claims and evidence](../evidence.md) defines the kinds of evidence.
