# The file in a query hit, `/QH2/H`

In the wiki, a query hit, `/QH2`, carries results of a search, and each `/QH2/H` in it describes one result (source QH2, revision 1659). This page covers names inside `/QH2/H` that describe the file itself, where the size of the file goes, and the hash in `/QH2/H/URN`. Other children of `/QH2` and of `/QH2/H` are outside its topic.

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

## The hash in /QH2/H/URN

In the wiki, the payload of `/QH2/H/URN` starts with a string that names a family (H4). The table gives the wiki's strings, each with its hash and the size of that hash (H5).

| String | Hash |
|---|---|
| `bitprint` or `bp` | SHA-1, 20 bytes, then the tiger-tree root, 24 bytes |
| `sha1` | SHA-1, 20 bytes |
| `tree:tiger/` or `ttr` | Tiger-tree root, 24 bytes |
| `md5` | MD5, 16 bytes |
| `ed2k` | ed2k root hash, a compound MD4, 16 bytes |

- **H4.** The payload of `/QH2/H/URN` starts with a string that names the family, followed by the URN in a text or a binary form. The wiki recommends that a text form be 8-bit (source QH2, revision 1659 of 2005-03-20, section */QH2/H/URN*).
- **H5.** The wiki gives these strings and hash sizes for `/QH2/H/URN` (source QH2, revision 1659 of 2005-03-20, section */QH2/H/URN*).

## What gtk-gnutella puts in /QH2/H/URN

In row W5, the payload is the string, one zero byte, then the bytes of the hash or hashes.

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W5 | /QH2/H/URN | gtk-gnutella | In each `/QH2/H` that it writes. When it knows the tiger-tree hash of the file: the string `bp`, one zero byte, 20 bytes of SHA-1, then 24 bytes of the tiger-tree root. Otherwise: the string `sha1`, one zero byte, then 20 bytes of SHA-1 | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`. Strings: `src/core/g2/build.c`, `G2_URN_BITPRINT` and `G2_URN_SHA1` |

W5 says what the cited code writes at the catalogued commit. It does not say that a release sent the child or that the network carries it. The row is about writing.

## Examples of /QH2/H/URN

The bytes are synthetic: they are not the output of a client, and the hashes are invented. Each example is a child alone, in a form that W5 describes. Its first five bytes are the control byte `50`, the length of the payload and the name `URN`.

| ID | String | Bytes |
|---|---|---|
| V1 | `sha1` | `50 19 55 52 4E 73 68 61 31 00 31 38 3F 46 4D 54 5B 62 69 70 77 7E 85 8C 93 9A A1 A8 AF B6` |
| V2 | `bp` | `50 2F 55 52 4E 62 70 00 C4 BF BA B5 B0 AB A6 A1 9C 97 92 8D 88 83 7E 79 74 6F 6A 65 5A 65 70 7B 86 91 9C A7 B2 BD C8 D3 DE E9 F4 FF 0A 15 20 2B 36 41 4C 57` |

The [fixtures](../tests/urn-in-hits.json) hold the same bytes with the decoded names and payloads, and `tools/check.py` decodes them.

## Related pages

[What a host offers](host-offers-in-hits.md) and [names that gtk-gnutella adds](gtk-gnutella-in-hits.md) cover other names inside `/QH2`. [Direct TCP ping and pong](../specifications/framing.md) explains the control byte and the length field. The [source catalogue](../sources.md) identifies the clients and the wiki page.
