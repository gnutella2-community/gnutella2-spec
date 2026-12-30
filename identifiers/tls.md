# The TLS child of /LNI, /PUSH and /QH2

This page covers the child packet `TLS` of `/LNI`, `/PUSH` and `/QH2`. In the wiki, its presence says that a node supports TLS connections (H2, H3, H5). The inspected gtk-gnutella writers give it an empty payload (W1 to W3).

## Payload

| Path | Payload | From |
|---|---|---|
| /LNI/TLS | Empty | H1, H2, W1 |
| /PUSH/TLS | Empty | H3, W2 |
| /QH2/TLS | Empty | H4, H5, W3 |

## What the inspected writers put in it

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W1 | /LNI/TLS | gtk-gnutella | Empty | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_lni` and `g2_build_add_tls`. Condition: `src/core/tls_common.c`, `tls_enabled` |
| W2 | /PUSH/TLS | gtk-gnutella | Empty | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_push` and `g2_build_add_tls`. Condition: `src/core/tls_common.c`, `tls_enabled` |
| W3 | /QH2/TLS | gtk-gnutella | Empty | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_start` and `g2_build_add_tls`. Condition: `src/core/tls_common.c`, `tls_enabled` |

- **Condition.** When `tls_enabled` returns true, `g2_build_lni`, `g2_build_push` and `g2_build_qh2_start` each add the child, through `g2_build_add_tls`, to every packet that they build. In a build with `HAS_GNUTLS`, `tls_enabled` returns true. In other builds it returns false.

Each row says what the cited code writes at the catalogued commit. It does not say that a release sent the child or that the network carries it. All the rows are about writing.

## Example

The bytes are synthetic: they are not the output of a client. They hold the child alone. The control byte `10` gives a name of three bytes and no length field.

| ID | Child | Bytes |
|---|---|---|
| V1 | TLS | `10 54 4C 53` |

The [fixture](../tests/tls.json) holds the same bytes with the decoded name, and `tools/check.py` decodes them.

## In the wiki

- **H1.** The page *LNI* lists `/LNI/TLS` (source LNI, revision 85145 of 2014-02-09, section *Children*).
- **H2.** The presence of `/LNI/TLS` indicates that the node can initiate and receive TLS connections. Any node that supports TLS can send the child. The section defines no payload (source LNI, revision 85146 of 2014-02-09, section */LNI/TLS*).
- **H3.** `/PUSH/TLS` indicates that the sending host can accept TLS connections. It has no payload (source PUSH, revision 85150 of 2014-02-28, section */PUSH/TLS*).
- **H4.** The page *QH2* lists `/QH2/TLS` (source QH2, revision 85141 of 2014-02-09, section *Children*).
- **H5.** The presence of `/QH2/TLS` indicates that the node supports TLS connections. The section advises sending the child when the sender can initiate and receive them. The section defines no payload (source QH2, revision 85142 of 2014-02-09, section */QH2/TLS*).

In the 2023 export, H1, H3 and H4 cite the earliest revision by timestamp that lists the name, and H2, H3 and H5 the earliest that describes it.

## Related pages

The page [root packets and names](packets.md) lists the root names that the wiki lists. [The structure of a packet](../specifications/packet-structure.md) explains the control byte and the length field. [Keeping neighbours informed](../specifications/neighbour-information.md), [asking a node to connect back](../specifications/push.md) and [answering a search](../specifications/query-hit.md) cover the three packets. The [source catalogue](../sources.md) identifies the client, the wiki pages and the export.
