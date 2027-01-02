# Chatting with a user

Two users can exchange private messages over a TCP connection between their nodes. The connection opens with three blocks of headers (W1, W2, W8), as a connection to a hub does, and then carries G2 packets.

The two exports of the wiki do not describe this exchange. They say that `/QH2/PCH` marks a node that supports private chat ([query-hit#H15](query-hit.md#what-the-wiki-says)). This page therefore describes what two clients write. Shareaza calls other nodes and takes calls. The code of Quazaa covers the side of the caller only (R3).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading two clients on 31 December 2026, each at a pinned commit. No run is recorded.

On this page, the caller is the node that opens the chat, and the other node is the one that it calls.

## Opening the connection

The caller connects to the address of the other node and sends the first block. Each line ends with a carriage return and a line feed, and an empty line ends the block:

```text
CHAT CONNECT/0.2
Accept: application/x-gnutella2
User-Agent: ExampleClient 1.0
Listen-IP: 192.0.2.10:6346

```

The other node answers:

```text
CHAT/0.2 200 OK
Accept: application/x-gnutella2
Content-Type: application/x-gnutella2
User-Agent: ExampleServer 1.0
X-Nickname: Example

```

The caller confirms:

```text
CHAT/0.2 200 OK
Content-Type: application/x-gnutella2

```

`Accept` and `Content-Type` say that the connection carries G2 packets. Write both in the second block, as Shareaza does (W2). `X-Nickname` is the nickname of the user, and is optional (W2). When Shareaza takes no chats, it answers with `CHAT/0.2 503 Unavailable` (W3).

If the other node cannot accept connections, the caller can ask it with [a push](push.md) to connect back (W13). The caller still writes the first block on the connection that comes back.

Shareaza opens a new chat with `CHAT CONNECT/0.1`, and Quazaa with `CHAT CONNECT/0.2` (W1, W8). Both then write `CHAT/0.2` on a connection for G2 packets (W2, W8).

## The steps of a chat

1. **Get the profile.** A node sends `/UPROC` (W4, W9). The other one answers with the profile of its user in `/UPROD` (W5, [user-profile#W3](user-profile.md#what-the-inspected-clients-do)).
2. **Ask for the chat.** The node sends `/CHATREQ` with the GUID from the profile that it received (W4, W9).
3. **Answer.** The other node answers with `/CHATANS`, which accepts or refuses, or says that the user is away (W6).
4. **Talk.** When its request is accepted, the node starts the chat (R1, R2). Each message is one `/CMSG` (W7, W10).

Shareaza takes these steps whether it opened the connection or not: it sends its own `/CHATREQ` and answers that of the other node (W4, W6). So when Shareaza calls you, or when you call it, send your request and also answer its request. Quazaa sends a request as the caller (W9), and does not handle a `/CHATREQ` (R3).

## The GUID of the user

The profile gives the GUID as text, in the attribute `guid` of the element `gnutella` (W11, [user-profile#W3](user-profile.md#what-the-inspected-clients-do)). This is a profile in the form that Quazaa writes, with the nickname `Example`:

```xml
<?xml version="1.0"?><gprofile xmlns="http://www.shareaza.com/schemas/GProfile.xsd"><gnutella guid="33323130-3534-3736-3839-3A3B3C3D3E3F"/><identity><handle primary="Example"/></identity></gprofile>
```

[The page about the profile](user-profile.md#the-profile) says how the root element of Shareaza differs.

In a packet, the GUID has 16 bytes, but not in the order of the text. The text has five groups. The bytes of each of the first three groups are in reverse order in the packet, and the other bytes keep their order (W12). The GUID above has these bytes:

```text
30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F
```

## The packets

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /CHATREQ/USERGUID | The user that the sender wants to talk to | The GUID from the profile of that user, 16 bytes | W4, W9 |
| /CHATANS/USERGUID | The user that answers | The GUID of that user, 16 bytes | W6 |
| /CHATANS/ACCEPT | The user takes the chat | None | W6 |
| /CHATANS/AWAY | The user takes the chat, and has been away for some time | A string with the time, such as `0:25:10` | W6 |
| /CHATANS/DENY | The user refuses the chat | None | W6 |
| /CMSG/ACT | The message is an action of the sender, not something said | None | W7, W10 |
| /CMSG/BODY | The text of the message | A string | W7, W10 |

An answer has one of `ACCEPT`, `AWAY` and `DENY` (W6). After `ACCEPT` or `AWAY` the chat can start, and after `DENY` the node that asked closes the connection (R1, R2).

## Example

The bytes are synthetic: they are not the output of a client. The GUID is that of the profile above, which is also the node in the [example of a query hit](query-hit.md#example). The text of the message is `Hello`.

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The caller asks for a chat | `/CHATREQ` | `74 1A 43 48 41 54 52 45 51 78 10 55 53 45 52 47 55 49 44 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F` |
| V2 | The other user accepts | `/CHATANS` | `74 21 43 48 41 54 41 4E 53 78 10 55 53 45 52 47 55 49 44 30 31 32 33 34 35 36 37 38 39 3A 3B 3C 3D 3E 3F 28 41 43 43 45 50 54` |
| V3 | One of them writes | `/CMSG` | `5C 0B 43 4D 53 47 58 05 42 4F 44 59 48 65 6C 6C 6F` |

[The structure of a packet](packet-structure.md) explains the control byte and the length. The [fixtures](../tests/chat.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What the inspected clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | To open a new chat, Shareaza writes `CHAT CONNECT/0.1`, an `Accept` with `text/plain` and `application/x-gnutella2`, and `User-Agent`. It can add `Listen-IP`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::CChatSession`, `CChatSession::OnConnected`; `shareaza/Connection.cpp`, `CConnection::SendMyAddress`. Writing. |
| W2 | In the second and in the third block, on a connection for G2 packets, Shareaza writes `CHAT/0.2 200 OK`, `Accept`, `Content-Type` and `User-Agent`. It adds `X-Nickname` if the profile of its user has an identity or a location. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::OnHeadersComplete`; `shareaza/GProfile.cpp`, `CGProfile::IsValid`. Writing. |
| W3 | Shareaza answers a call with `CHAT/0.2 503 Unavailable` if the setting `ChatEnable` is off, or if the profile of its user has no identity and no location. By default the setting is on. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatCore.cpp`, `CChatCore::OnAccept`; `shareaza/GProfile.cpp`, `CGProfile::IsValid`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W4 | After the three blocks, Shareaza sends `/UPROC`, whichever node opened the connection. The GUID in its `/CHATREQ` is that of the profile that it received. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::OnEstablished`, `CChatSession::OnProfileDelivery`. Writing. |
| W5 | Shareaza answers a `/UPROC` with `/UPROD` and the child `XML`, if its profile has an identity or a location and the setting `ServeProfile` is on. By default it is on. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::OnProfileChallenge`; `shareaza/GProfile.cpp`, `CGProfile::IsValid`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W6 | Shareaza answers a `/CHATREQ` with `/CHATANS`. `USERGUID` holds its own GUID. If the request has the same GUID, `ACCEPT` follows, or `AWAY` when the user has not used the program for longer than the setting `AwayMessageIdleTime`, 20 minutes by default. If not, `DENY` follows. The time in `AWAY` has hours, minutes and seconds, with the days before them after the first day. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::OnChatRequest`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W7 | Shareaza writes a message as `/CMSG` with `BODY`. For an action, `ACT` comes before it. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::SendPrivateMessage`. Writing. |
| W8 | To open a chat, Quazaa writes `CHAT CONNECT/0.2`, `Accept: application/x-gnutella2`, `User-Agent` and `Listen-IP`. Its third block has `CHAT/0.2 200 OK` and `Content-Type`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::onConnectNode`, `CChatSessionG2::parseOutgoingHandshake`, `CChatSessionG2::send_ChatOK`. Writing. |
| W9 | After the three blocks of a chat that it opened, Quazaa sends `/UPROC`. The GUID in its `/CHATREQ` is that of the profile that it received. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::parseOutgoingHandshake`, `CChatSessionG2::sendStartups`, `CChatSessionG2::onUPROD`. Writing. |
| W10 | Quazaa writes a message as `/CMSG` with `BODY`. For an action, `ACT` comes before it. A message that is not an action comes from the document of its editor, and has the formatting in BBCode, a markup with tags in square brackets. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::sendMessage`; `Quazaa/Chat/chatconverter.cpp`, `CChatConverter::toBBCode`; `Quazaa/UI/dialogprivatemessages.cpp`, `CDialogPrivateMessages::onMessageSent`. Writing. |
| W11 | Shareaza writes the GUID of its user in the attribute `guid` of the element `gnutella` in the profile. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/GProfile.cpp`, `CGProfile::Create`. Writing. |
| W12 | In the text of a GUID, both clients write the first three groups as integers of 32, 16 and 16 bits, most significant digit first. In a packet, these integers are little-endian. The other eight bytes have the same order in both. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/Hashes/HashStringConversion.cpp`, `toGuid`; `shareaza/ChatSession.cpp`, `CChatSession::OnChatRequest`. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/g2packet.h`, `G2Packet::writeGUID`; `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::onUPROC`. Writing. |
| W13 | When an attempt to connect to the node has started and ends with an error, or when it already knows that the node needs a push, Shareaza can ask it with a push to connect back. It writes the first block of the chat on the connection that comes back. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::Connect`, `CChatSession::SendPush`, `CChatSession::OnPush`, `CChatSession::OnConnected`, `CChatSession::OnDropped`. Writing. |
| R1 | Shareaza starts the chat at an `ACCEPT` or an `AWAY`, and closes the connection at a `DENY`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/ChatSession.cpp`, `CChatSession::OnChatAnswer`. Reading. |
| R2 | Quazaa starts the chat at an `ACCEPT` or an `AWAY`, and closes the connection at a `DENY`. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::onCHATANS`. Reading. |
| R3 | In a chat, Quazaa handles `/UPROC`, `/UPROD`, `/CHATANS` and `/CMSG`. Its code for incoming connections recognises a neighbour and a web request, and no call for a chat. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/Chat/chatsessiong2.cpp`, `CChatSessionG2::onPacket`; `Quazaa/NetworkCore/handshake.cpp`, `CHandshake::onRead`. Reading. |

Each row says what the cited code does at that commit. It does not say that a release sent such a packet or that the network carries it.

## Related pages

[Asking for a user profile](user-profile.md) covers `/UPROC`, `/UPROD` and the XML of a profile. [Opening a TCP connection](tcp-connection.md) describes the three blocks between two neighbours. [Browsing the files of a node](browse-host.md) covers `/PCH` in the answer to a request to browse. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
