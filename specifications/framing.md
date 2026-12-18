# Direct TCP ping and pong

**Status.** Working example. The data is synthetic and no run is recorded.

## F1 · Reading the historical description

The [FRAME source](../sources.md) describes the header first in general terms and then defines the length count in detail. For an empty body the control byte can indicate zero length octets. With a two-byte name, the following two representations give the same decoded packet.

| Claim | Length field | Name | Synthetic bytes |
|---|---|---|---|
| F2 | Omitted | /PI | `08 50 49` |
| F2 | Omitted | /PO | `08 50 4F` |
| F3 | One zero octet | /PI | `48 00 50 49` |
| F3 | One zero octet | /PO | `48 00 50 4F` |

The upper two bits of the control byte select the width of the length field. Bits 5 through 3 store one less than the name length. The two forms preserve the same name and empty body. Keep the original bytes with the decoded tree to distinguish the encodings.

## F4 · An illustrative packet tree

`44 07 58 40 04 41 00 00 00 00` represents an illustrative parent X and one child A. The seven bytes in the parent body contain the complete child. The four final zeros form the child's payload. The parent has no payload.

The path is `/X/A`. This notation follows FRAME. X and A are fixture names with no assigned semantics here. They are outside the [historical root inventory](../identifiers/packets.md).

The [fixtures](../tests/framing.json) hold all five byte strings with their decoded trees.

## P1 and P2 · What to observe

The historical PI and PO pages describe a direct ping and its answer. A run can establish which form each endpoint actually emits for its role. Record the request and response independently using the [run sheet](../tests/run.md). One exchange shows one endpoint sending a ping and the other answering. Scope conclusions to the observed builds, roles and conditions.
