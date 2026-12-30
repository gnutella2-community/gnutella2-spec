# Advertising a hub

A hub makes itself known with the packet `/HAW`, the hub advertising walker. It sends its own address to a neighbouring hub, which stores the address and passes the packet on to another hub. In this way, the address of a hub reaches distant parts of the network, and the network stays connected (H1). Only hubs send this packet, and only to hubs (H2). A leaf does not need it.

This packet is different from [`/KHL`](neighbour-information.md#other-hubs-khl), in which a node names the hubs that it knows to a neighbour. `/HAW` names one hub, its author, and travels further.

**Status.** Working description. The byte examples are synthetic. The source claims come from reading two clients on 30 December 2026, each at a pinned commit. No run is recorded.

## The walk

1. **A hub creates a `/HAW`** with its address in `NA`, a new random GUID, a TTL of 100 and a hop count of 0. It does this about every five minutes for each neighbouring hub, with a timer for each (H2).
2. **It sends the packet** to that neighbour, and notes the GUID and the neighbour (H2).
3. **The neighbour stores the address** among the hubs that it knows (H3). [Finding hubs and keeping connections](connections.md) says what these addresses are for.
4. **The neighbour notes the GUID** and the hub from which the packet came (H3).
5. **It passes the packet on**, unless the TTL is 0. It lowers the TTL by 1 and raises the hop count by 1. Then it sends the packet to one neighbouring hub, chosen at random among those that have not had this packet (H3).
6. **The next hub does the same** from step 3.

The GUID identifies the packet, not the hub. It lets a hub that receives the same packet again choose a neighbour that has not had it. For this reason each new `/HAW` needs a new GUID (H2, H4).

## The packet: /HAW

The payload has 18 bytes: the TTL in one byte, the hop count in one byte, and the GUID in 16 bytes (H4). The children come before it:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /HAW/NA | The address of the hub that created the packet. It is required | A [node address](data-types.md#node-addresses) | H2, H5 |
| /HAW/HS | The status of the hub | Not described. Two clients write the number of leaves in 16 bits | H5, W1, W2 |
| /HAW/V | The software of the hub | A [vendor code](../identifiers/vendors.md) of four bytes in what two clients write | H5, W1, W2 |

## Example

The bytes are synthetic: they are not the output of a client. The hub is at 198.51.100.2, port 6346, an address reserved for documentation. It has 120 leaves. The GUID and the vendor code `TEST` are invented. The integers are little-endian. [The structure of a packet](packet-structure.md) explains the control byte, the length and the zero byte before the payload.

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The hub advertises itself | `/HAW` | `54 2A 48 41 57 48 06 4E 41 C6 33 64 02 CA 18 48 02 48 53 78 00 40 04 56 54 45 53 54 00 64 00 90 91 92 93 94 95 96 97 98 99 9A 9B 9C 9D 9E 9F` |

After the zero byte, the payload starts with `64 00`: the TTL of 100 and the hop count of 0.

The [fixture](../tests/hub-advertisement.json) holds the same bytes with their names and payloads. `tools/check.py` builds the bytes from it and compares them with the page.

## What the inspected clients write

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | Shareaza writes `NA`, then `HS` with the number of its connected leaves in 16 bits, then `V`. The TTL is 100, the hop count is 0 and the GUID is new. `NA` has six bytes. For a neighbour that is connected over IPv6 it has 24: six zero bytes, then the IPv6 address and its port. It sends the packet to a neighbour that is not a leaf, when it is a hub, or when it is not a leaf and meets its own conditions for a hub. The default of the setting `HAWPeriod` is five minutes. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::OnRun`, `CG2Neighbour::SendHAW`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | Quazaa writes `NA` with six bytes for IPv4 or 18 for IPv6, then `V`, then `HS` with the number of its G2 leaves in 16 bits. The TTL is 100, the hop count is 0 and the GUID is new. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendHAW`. Writing. |

Each row says what the cited code writes at that commit. It does not say that a release sent such a packet or that the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/HAW` spreads the addresses of hubs to distant parts of the network, so that it stays well connected. Each hub periodically creates one with its own address. A hub that receives one stores the address and forwards the packet to one neighbour, and this goes on until the TTL is 0. | History. HAW, revision 2962, section */HAW*. |
| H2 | Only a hub should send a `/HAW`, and only to a hub. A timer for each neighbour leads to a new packet about every five minutes. A new packet has a TTL of 100, a hop count of 0 and a random GUID. The sender records that this neighbour has had the GUID. `NA` must be there, with the address of the hub that created the packet. | History. HAW, revision 2962, section *Sending*. |
| H3 | A receiver stores the address in `NA`. It does not forward a packet with a TTL of 0. Otherwise it lowers the TTL by 1, raises the hop count by 1 and sends the packet to a random neighbouring hub that has not seen it. It records the GUID with the hub that sent the packet. | History. HAW, revision 2962, section *Receiving*. |
| H4 | The payload is the TTL in one byte, the hop count in one byte and a GUID of 16 bytes. The GUID identifies the packet and not the node, and is new for each new packet. | History. HAW, revision 2962, section *Payload*. |
| H5 | The children are `NA`, the network address, `HS`, the hub status, and `V`, the vendor code. The page does not describe the payload of any of them. | History. HAW, revision 2962, section *Children*. |

## Related pages

[Being a hub or a leaf](hub-or-leaf.md) says what else a hub has to do. [Keeping neighbours informed](neighbour-information.md) covers the packets that a node sends about itself and the hubs that it knows. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
