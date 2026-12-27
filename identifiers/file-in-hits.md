# The file in a query hit, `/QH2/H`

In the wiki, a query hit, `/QH2`, carries results of a search, and each `/QH2/H` in it describes one result (source QH2, revision 1659). This page covers names inside `/QH2/H` that describe the file itself, and where the size of the file goes. Other children of `/QH2` and of `/QH2/H` are outside its topic.

## Names

Each row gives a name by its full path. The slash only separates the names. Names are case-sensitive.

| Path | What it describes |
|---|---|
| /QH2/H/COM | A user's comment on the file, or a rating of it |
| /QH2/H/CT | When the file was created |
| /QH2/H/DN | The name of the file, and its size when `/QH2/H/SZ` is absent |
| /QH2/H/ID | A number for the file on the system that holds it |
| /QH2/H/MD | Metadata of the file, as XML |
| /QH2/H/PART | How much of an incomplete file is available |
| /QH2/H/PART/MT | When an incomplete file last changed |
| /QH2/H/SZ | The size of the file |
| /QH2/H/URN | A uniform resource name (URN) for the file, which can contain a hash |

The names and their meanings come from the wiki page *QH2* (source QH2). [Another page](../archive/names-in-hits.md) gives the revisions that first list and describe them. A row of this table makes no claim about client support.

## The size of the file

These claims give what the wiki says about the size in `/QH2/H/DN` and `/QH2/H/SZ`.

- **H1.** The payload of `/QH2/H/DN` is a 32-bit size, followed by the name, unless H2 applies (source QH2, revision 1659 of 2005-03-20).
- **H2.** When `/QH2/H/SZ` is present, `/QH2/H/DN` holds the name without that size (source QH2, revision 1659 of 2005-03-20).
- **H3.** The payload of `/QH2/H/SZ` is an integer of 32 or of 64 bits (source QH2, revision 1659 of 2005-03-20).

The table gives what the writers cited here, gtk-gnutella's and GnucDNA's, put in these children. H2 and W1 differ on what `/QH2/H/DN` holds before the name when `/QH2/H/SZ` is present.

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W1 | /QH2/H/DN | GnucDNA | When it writes `DN`: four zero bytes, then the name | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QH2`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W2 | /QH2/H/DN | gtk-gnutella | When it writes `DN` and the size fits in 32 bits: the size as four bytes, little-endian, then the name. When it writes `DN` and the size does not fit in 32 bits: the name alone | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`. Encoder: `src/lib/endian.h`, `poke_le32` |
| W3 | /QH2/H/SZ | GnucDNA | In each `/QH2/H` that it writes: the size as eight bytes, a 64-bit integer copied as it is in memory | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `G2Protocol.cpp`, `CG2Protocol::Encode_QH2`. Encoder: `G2Protocol.cpp`, `CG2Protocol::WritePacket` |
| W4 | /QH2/H/SZ | gtk-gnutella | When it writes `DN` and the size does not fit in 32 bits: the size as eight bytes, little-endian. Otherwise it writes no `SZ` | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`. Encoder: `src/lib/endian.h`, `poke_le64` |

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the packet or that the network carries it. All the rows are about writing.

## Related pages

[What a host offers](host-offers-in-hits.md) and [names that gtk-gnutella adds](gtk-gnutella-in-hits.md) cover other names inside `/QH2`. The [source catalogue](../sources.md) identifies the clients and the wiki page.
