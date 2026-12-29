# Root packets

A root packet is one that no other packet contains. Its name is written here with a leading slash.

## Pages of this reference about root packets

- `/PI` and `/PO`: [direct TCP ping and pong](../specifications/framing.md), and [names inside a ping and a pong](ping-pong.md).
- `/KHL`: [keeping neighbours informed](../specifications/neighbour-information.md), and [names inside a /KHL](khl.md).
- `/KHLR` and `/KHLA`: [asking a hub for other hubs](../specifications/hub-list-request.md).
- `/LNI`: [keeping neighbours informed](../specifications/neighbour-information.md), [the uptime of a node](node-uptime.md), [the TLS child](tls.md), and [vendor codes](vendors.md) for `/LNI/V`.
- `/PUSH`: [asking a node to connect back](../specifications/push.md), and [the TLS child](tls.md).
- `/Q2`, `/QKR`, `/QKA` and `/QA`: [searching through hubs](../specifications/search.md).
- `/QHT`: [telling a hub what a node shares](../specifications/query-hash-tables.md).
- `/QH2`: [answering a search](../specifications/query-hit.md), [the file in a query hit](file-in-hits.md), [what a host offers](host-offers-in-hits.md), [names that gtk-gnutella adds](gtk-gnutella-in-hits.md), [the TLS child](tls.md), and [the uptime of a node](node-uptime.md) for `/QH2/UP`.

## Names that the wiki lists

The two wiki templates list 18 root packet names. 17 of the names have a page of their own in both exports. `KHLR` is listed without a page. A row here records that the wiki lists the name. It makes no claim about client support. The source is the wiki page of the packet for `/PI` and `/PO`, and the two templates for the other names.

| Path | Page in both exports | Source |
|---|---|---|
| /CRAWLA | yes | ROOTS |
| /CRAWLR | yes | ROOTS |
| /HAW | yes | ROOTS |
| /KHL | yes | ROOTS |
| /KHLA | yes | ROOTS |
| /KHLR | absent | ROOTS |
| /LNI | yes | ROOTS |
| /PI | yes | PI |
| /PO | yes | PO |
| /PUSH | yes | ROOTS |
| /Q2 | yes | ROOTS |
| /QA | yes | ROOTS |
| /QH2 | yes | ROOTS |
| /QHT | yes | ROOTS |
| /QKA | yes | ROOTS |
| /QKR | yes | ROOTS |
| /UPROC | yes | ROOTS |
| /UPROD | yes | ROOTS |

The [source catalogue](../sources.md) identifies both templates and both exports. The names X and A in the compound example of the [framing page](../specifications/framing.md#a-compound-packet) are illustrative and are outside this inventory.
