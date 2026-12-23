# The uptime that a node reports

A node can report how long it has been running in a child packet named `UP`. This page covers the uptime that a node reports about itself in `/LNI`, which carries information about the node, and in `/QH2`, a query hit: where the wiki lists and describes the name, and what the writers cited here put in it. Other packets and other children are outside its topic.

## What the wiki says

- **H1.** The page *LNI* lists `/LNI/UP`, the uptime, as a child of `/LNI` (source LNI, revision 2893 of 2009-01-18).
- **H2.** The page *LNI* describes `/LNI/UP` in a section of its own. The payload is the uptime of the node in seconds, and its length depends on the value. The section states no byte order. A hub or a leaf can send it (source LNI, revision 85127 of 2014-01-18).
- **H3.** The page *QH2* does not list a child `UP` of `/QH2` (source QH2, every revision in the 2023 export).

In the 2023 export, H1 cites the earliest revision by timestamp that lists the name, and H2 the earliest that describes it. A name can be older: W1 cites code of 2006.

## What the writers put in it

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the packet or that the network carries it. All the rows are about writing. This page does not cover how a client reads the value.

| ID | Path | Source | Writer | Encoder | Payload |
|---|---|---|---|---|---|
| W1 | /LNI/UP | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7` | `G2Protocol.cpp`, `CG2Protocol::Encode_LNI` | `G2Protocol.cpp`, `CG2Protocol::WritePacket` | Four bytes: a 32-bit integer, copied as it is in memory |
| W2 | /LNI/UP | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_lni` and `g2_build_add_uptime` | `src/lib/misc.h`, `vlint_encode` | A little-endian integer of variable length, without its trailing zero bytes |
| W3 | /QH2/UP | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_qh2_start` and `g2_build_add_uptime` | `src/lib/misc.h`, `vlint_encode` | As in W2: a little-endian integer of variable length, without its trailing zero bytes |

- **Conditions.** `CG2Protocol::Encode_LNI` and `g2_build_lni` add the child to each `/LNI` packet that they build. `g2_build_qh2_start` adds it to each `/QH2` packet that it begins.
- **Value.** Each writer computes the seconds between a start time and the current time.
- **Byte order.** W1 has the byte order of the machine, with no conversion. W2 and W3 have little-endian order.
- **Length.** W1 has a fixed length. W2 and W3 have a variable one.

A related page records [other names that gtk-gnutella adds to a query hit](gtk-gnutella-in-hits.md). The [source catalogue](../sources.md) identifies the clients, the wiki pages and the export.
