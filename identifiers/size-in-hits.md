# The size of a file in a query hit

This page covers where the writers cited here, gtk-gnutella's and GnucDNA's, put the size of a file in a query hit. It covers the children `/QH2/H/DN` and `/QH2/H/SZ`. [Names that describe the file in a query hit](file-in-hits.md) records the names. Other children and other packets are outside its topic.

## What the wiki says

- **H1.** The payload of `/QH2/H/DN` is a 32-bit size, followed by the name, unless H2 applies (source QH2, revision 1659 of 2005-03-20).
- **H2.** When `/QH2/H/SZ` is present, `/QH2/H/DN` holds the name without that size (source QH2, revision 1659 of 2005-03-20).
- **H3.** The payload of `/QH2/H/SZ` is an integer of 32 or of 64 bits (source QH2, revision 1659 of 2005-03-20).

## What the writers put in them

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the packet or that the network carries it. All the rows are about writing.

H2 and W1 differ on what `/QH2/H/DN` holds before the name when `/QH2/H/SZ` is present.

| ID | Path | Source | Writer | Encoder | Payload |
|---|---|---|---|---|---|
| W1 | /QH2/H/DN | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7` | `G2Protocol.cpp`, `CG2Protocol::Encode_QH2` | `G2Protocol.cpp`, `CG2Protocol::WritePacket` | When it writes `DN`: four zero bytes, then the name |
| W2 | /QH2/H/DN | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_qh2_add` | `src/lib/endian.h`, `poke_le32` | When it writes `DN` and the size fits in 32 bits: the size as four bytes, little-endian, then the name. When it writes `DN` and the size does not fit in 32 bits: the name alone |
| W3 | /QH2/H/SZ | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7` | `G2Protocol.cpp`, `CG2Protocol::Encode_QH2` | `G2Protocol.cpp`, `CG2Protocol::WritePacket` | In each `/QH2/H` that it writes: the size as eight bytes, a 64-bit integer copied as it is in memory |
| W4 | /QH2/H/SZ | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_qh2_add` | `src/lib/endian.h`, `poke_le64` | When it writes `DN` and the size does not fit in 32 bits: the size as eight bytes, little-endian. Otherwise it writes no `SZ` |

The [source catalogue](../sources.md) identifies the clients, the wiki page and the export.
