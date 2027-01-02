# Asking for a user profile

A user profile is a small XML document in which a user can present themselves to others, for example with a nickname. A node asks another node for its profile with `/UPROC`, and the other node answers with `/UPROD`. A client works without this exchange: a node with no profile to give does not answer (H1).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading three clients on 30 December 2026, each at a pinned commit. No run is recorded.

## The exchange

1. The node that wants the profile sends `/UPROC`, the profile challenge. It has no payload and no children (H1).
2. The other node answers with `/UPROD`, the profile delivery, if it has a profile to give (H1, H2). The packet has no payload of its own, and one child:

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /UPROD/XML | The profile | A string of XML | H2 |

The wiki pages about the two packets do not say how they travel. Shareaza sends `/UPROC` on a TCP connection to a neighbour (W1), and Quazaa answers one on a chat connection (W3). In a [chat](chat.md), the profile gives the GUID that the next packet needs. `/UPROD` is also part of the answer to a request to [browse a node](browse-host.md).

The name *challenge* comes from a plan. The wiki says that the first packet can bring a random token, which the other node signs to prove its identity, and that this is under development (H3). The page about `/UPROC` defines no payload for a token (H1).

A query hit can carry the nickname of a user without this exchange, in [`/QH2/UPRO/NICK`](query-hit.md#what-the-node-offers).

## The profile

The wiki names a schema for the profile and does not give it (H3). The profile of a Shareaza user has the root element `gProfile` in the namespace `http://www.shareaza.com/schemas/GProfile.xsd`. The nickname is the attribute `primary` of `handle`, inside `identity` (S1). Quazaa writes the same elements for the nickname, with the root `gprofile` in lower case (W3). In XML, the two names of the root are different. The example below uses `gProfile`.

## Example

The bytes are synthetic: they are not the output of a client. The profile has only the nickname `Example`:

```xml
<gProfile xmlns="http://www.shareaza.com/schemas/GProfile.xsd"><identity><handle primary="Example"/></identity></gProfile>
```

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | A node asks for the profile | `/UPROC` | `20 55 50 52 4F 43` |
| V2 | The other node sends it | `/UPROD` | `64 7F 55 50 52 4F 44 50 7A 58 4D 4C 3C 67 50 72 6F 66 69 6C 65 20 78 6D 6C 6E 73 3D 22 68 74 74 70 3A 2F 2F 77 77 77 2E 73 68 61 72 65 61 7A 61 2E 63 6F 6D 2F 73 63 68 65 6D 61 73 2F 47 50 72 6F 66 69 6C 65 2E 78 73 64 22 3E 3C 69 64 65 6E 74 69 74 79 3E 3C 68 61 6E 64 6C 65 20 70 72 69 6D 61 72 79 3D 22 45 78 61 6D 70 6C 65 22 2F 3E 3C 2F 69 64 65 6E 74 69 74 79 3E 3C 2F 67 50 72 6F 66 69 6C 65 3E` |

[The structure of a packet](packet-structure.md) explains the control byte and the length. The [fixtures](../tests/user-profile.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What the inspected clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | The profile that Shareaza keeps for its own user has the root `gProfile` with this namespace. Its nickname is the attribute `primary` of the element `handle` in `identity`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/GProfile.cpp`, `CGProfile::CGProfile`, `CGProfile::xmlns`, `CGProfile::GetNick`. |
| W1 | Shareaza sends an empty `/UPROC` on a new G2 connection. It answers a `/UPROC` with `/UPROD` and the child `XML`, if its profile has an identity or a location and the setting `ServeProfile` is on. By default it is on. The text starts with an XML header. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/G2Neighbour.cpp`, `CG2Neighbour::SendStartups`, `CG2Neighbour::OnProfileChallenge`; `shareaza/GProfile.cpp`, `CGProfile::IsValid`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | g2cd answers a `/UPROC` with `/UPROD` and the child `XML`, only if it has a profile and is set to send it. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2Packet.c`, `handle_UPROC`. Writing. |
| W3 | On a chat connection, Quazaa answers a `/UPROC` with `/UPROD` and the child `XML`. The text starts with an XML header. Its root is `gprofile`, with the GUID in the element `gnutella` and the nickname in `identity`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::onUPROC`. Writing. |

Each row says what the cited code writes at that commit. It does not say that a release sent such a packet or that the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/UPROC` asks another node for its user profile. The receiver answers with a profile if one is available. No payload and no children are defined. | History. UPROC, revision 2913, sections *Sending*, *Receiving*, *Payload* and *Children*. |
| H2 | `/UPROD` answers a `/UPROC`. It has no payload and one child, `XML`, which holds a string of XML in the schema for Gnutella user profiles. | History. UPROD, revision 2926, sections *Sending*, *Payload*, *Children* and */UPROD/XML*. |
| H3 | User profiles are XML documents in a schema, which the page leaves to be added. The challenge can bring a random token that the other node signs and returns, to prove its identity. The page calls this safeguard under development. | History. PROFILE, revision 1663, sections *Introduction*, *gProfile Schema* and *Profile Challenge and Response/Delivery*. |

## Related pages

[Answering a search](query-hit.md) covers the nickname and the profile in a result. [Keeping neighbours informed](neighbour-information.md) covers what a node says about itself on a new connection. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
