# Browsing the files of a node

A user can ask a node for the list of all the files that it shares, without a search. The request is an HTTP request on a TCP connection to the node (H1). The answer is a stream of G2 packets: a query hit for the files, and packets that arrange them in folders (H2, H3).

**Status.** Working description. The byte examples are synthetic. The source claims come from reading two clients on 31 December 2026, each at a pinned commit. No run is recorded.

## The request

A node that can be browsed says so in its query hits, with [`/QH2/BH`](query-hit.md#what-the-node-offers). Open a TCP connection to its address and ask for `/` with the header `Accept: application/x-gnutella2` (H1). The header says that you want G2 packets. Do not name `application/x-gnutella-packets`, the type for Gnutella, beside it: gtk-gnutella then answers with Gnutella packets (W5).

For example:

```text
GET / HTTP/1.1
Host: 192.0.2.7:6346
User-Agent: ExampleClient 1.0
Accept: application/x-gnutella2
Connection: close

```

If the node cannot accept connections, ask it with [a push](push.md) to connect back (W8). Send the same request on the connection that comes back.

## The answer

The answer starts with a status line and headers. `Content-Type` is `application/x-gnutella2` (W1, W5). If the request had the header `Accept-Encoding`, the body can be compressed, and `Content-Encoding` says how (W1, W5). `Content-Length` gives the size of the body, or `Transfer-Encoding: chunked` says that it comes in chunks (W1, W5). Without either header, the body ends when the connection closes (W5).

The body is a series of root packets, one after the other, in the form that [the structure of a packet](packet-structure.md) describes. These packets can be in it:

| Packet | What it holds | Claims |
|---|---|---|
| `/QH2` | The files, as in [the answer to a search](query-hit.md) | H2, W1, W5 |
| `/VF` | The files arranged in albums | H3, W2 |
| `/PF` | The files arranged in the folders where they are | H3, W3 |
| `/UPROD` | The [profile of the user](user-profile.md) | W1 |
| `/UPROAVTR` | The picture of the user | W1 |
| `/PCH` | The user takes [private chats](chat.md). It has no payload and no children | W1 |

The wiki names the first three (H2, H3). Read the packets that you know and ignore the others: gtk-gnutella does so, and takes `/QH2` alone (R2).

The results are not all alike. Shareaza adds the child `ID` to each `/QH2/H`, with the number of the file (W4). gtk-gnutella writes only the [hash of each file](query-hit.md#the-hashes-of-a-file), without its name or its size (W5).

## Albums and folders

`/VF` and `/PF` arrange the same files in two ways. An album groups files by what they are, such as the songs of one record. A folder is a folder on the disk of the node. The wiki names the two packets and does not describe their children (H3). The names below come from what Shareaza writes.

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /VF/MD | The album: its kind and its name or other properties | A string of XML, as in [metadata](metadata.md) | W2 |
| /VF/VF | An album inside this one | None | W2 |
| /VF/FILES | The files in this album | One integer of 32 bits for each file | W2 |
| /PF/DN | The name of the folder | A string | W3 |
| /PF/PF | A folder inside this one | None | W3 |
| /PF/FILES | The files in this folder | One integer of 32 bits for each file | W3 |

- **The numbers in `FILES`** are those of `/QH2/H/ID` in the same answer (W2, W3, W4). They join a file in the tree with its result. A number can lack a result, because Shareaza sends results only for files that are available and have a SHA-1 hash (W1). Like other [integers](data-types.md), they have the byte order of the packet.
- **The root `/VF`** is the top album of the library. It can have an `MD` of its own (W2).
- **The root `/PF`** has no name. It holds one `PF` for each folder at the top of the library (W3).
- **Folders without files.** Shareaza leaves out an album or a folder with no shared files in it or below it (W2, W3). When nothing is shared, the root `/PF` is empty and there is no `/VF`.

## The picture of the user

| Path | What it says | Payload | Claims |
|---|---|---|---|
| /UPROAVTR/NAME | The name of the picture file, without its folder | A string | W1 |
| /UPROAVTR/BODY | The picture | The bytes of the file | W1 |

## Example

The bytes are synthetic: they are not the output of a client. The node shares one folder, `Music`, with one file, whose `/QH2/H/ID` is 1. The file belongs to the album `River songs`. The payload of `/VF/VF/MD` in the example is:

```xml
<musicAlbums xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.shareaza.com/schemas/musicAlbum.xsd"><musicAlbum title="River songs"/></musicAlbums>
```

| ID | Step | Packet | Bytes |
|---|---|---|---|
| V1 | The album with its file | `/VF` | `4C D4 56 46 4C D0 56 46 48 C1 4D 44 3C 6D 75 73 69 63 41 6C 62 75 6D 73 20 78 6D 6C 6E 73 3A 78 73 69 3D 22 68 74 74 70 3A 2F 2F 77 77 77 2E 77 33 2E 6F 72 67 2F 32 30 30 31 2F 58 4D 4C 53 63 68 65 6D 61 2D 69 6E 73 74 61 6E 63 65 22 20 78 73 69 3A 6E 6F 4E 61 6D 65 73 70 61 63 65 53 63 68 65 6D 61 4C 6F 63 61 74 69 6F 6E 3D 22 68 74 74 70 3A 2F 2F 77 77 77 2E 73 68 61 72 65 61 7A 61 2E 63 6F 6D 2F 73 63 68 65 6D 61 73 2F 6D 75 73 69 63 41 6C 62 75 6D 2E 78 73 64 22 3E 3C 6D 75 73 69 63 41 6C 62 75 6D 20 74 69 74 6C 65 3D 22 52 69 76 65 72 20 73 6F 6E 67 73 22 2F 3E 3C 2F 6D 75 73 69 63 41 6C 62 75 6D 73 3E 60 04 46 49 4C 45 53 01 00 00 00` |
| V2 | The folder with its file | `/PF` | `4C 18 50 46 4C 14 50 46 48 05 44 4E 4D 75 73 69 63 60 04 46 49 4C 45 53 01 00 00 00` |
| V3 | The user takes private chats | `/PCH` | `10 50 43 48` |

The [fixtures](../tests/browse-host.json) hold the same bytes with their names and payloads. `tools/check.py` builds the bytes from them and compares them with the page.

## What the inspected clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | To a request with this `Accept`, Shareaza answers with `Content-Type`, `Content-Length` and, when it compresses the body, `Content-Encoding: deflate`. It writes the packets in this order: `/UPROD`, `/VF`, `/PF`, `/QH2`, `/UPROAVTR` with `NAME` and `BODY`, `/PCH`. The setting `ServeProfile` decides on the profile and the picture, `ServeFiles` on the files, the albums and the folders, and `ChatEnable` on `/PCH`. By default the three are on. It writes none of these packets when both `ServeProfile` and `ServeFiles` are off. `/UPROD` and `/UPROAVTR` need a profile with an identity or a location, and `/UPROAVTR` also needs a picture. `/VF`, `/PF` and `/QH2` need G2 to be on. A `/QH2` holds only files that are shared, available and have a SHA-1 hash. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::RequestHostBrowse`; `shareaza/LocalSearch.cpp`, `CLocalSearch::ExecuteSharedFiles`; `shareaza/LibraryMaps.cpp`, `CLibraryMaps::Browse`; `shareaza/GProfile.cpp`, `CGProfile::CreateAvatar`, `CGProfile::IsValid`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | Shareaza writes the top album of its library as a root `/VF` with `MD`, then a `VF` for each album inside it, then `FILES` for the files that are directly in it. `MD` is present when the album has a schema. Its root is the plural name in the schema, with one element inside it. An album without shared files in it or below it, or with a private schema, is left out. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::ExecuteSharedFiles`, `CLocalSearch::AlbumToPacket`; `shareaza/Schema.cpp`, `CSchema::Instantiate`; `shareaza/Packet.h`, `CPacket::WriteLongBE`. Writing. |
| W3 | Shareaza writes a root `/PF` with a `PF` for each folder at the top of its library. Each `PF` has `DN`, then a `PF` for each folder inside it, then `FILES` for the files that are directly in it. A folder without shared files in it or below it is left out. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::FoldersToPacket`, `CLocalSearch::FolderToPacket`; `shareaza/Packet.h`, `CPacket::WriteLongBE`. Writing. |
| W4 | In the answer to a request to browse, Shareaza writes `/QH2/H/ID` with the number that `FILES` has for the file. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::AddHitG2`, `CLocalSearch::AlbumToPacket`, `CLocalSearch::FolderToPacket`. Writing. |
| W5 | To a request with this `Accept`, gtk-gnutella answers with `/QH2` packets alone, when browsing is on. If `Accept` also names `application/x-gnutella-packets`, it answers with Gnutella packets. Each `/QH2/H` has `URN` and no other child. It can compress the body with gzip or deflate. It sends the body in chunks if it takes the client to support them. If not, it writes no length and closes the connection at the end. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/uploads.c`, `prepare_browse_host_upload`, `upload_request_special`, `supports_chunked`; `src/core/bh_upload.c`, `browse_host_read_qhits`; `src/core/g2/build.c`, `g2_build_qh2_results`, `g2_build_qh2_add`. Writing. |
| W6 | Shareaza asks for `/` with an `Accept` that names `application/x-gnutella2` among other types, with `Accept-Encoding: deflate` and `Connection: close`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/HostBrowser.cpp`, `CHostBrowser::SendRequest`. Writing. |
| W7 | gtk-gnutella asks a G2 node for `/` with `Accept: application/x-gnutella2` and `Accept-Encoding: deflate`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/downloads.c`, `download_browse_start`, `download_send_request`. Writing. |
| W8 | When an attempt to connect to the node has started and ends without a connection, or when it already knows that the node needs a push, Shareaza can ask it with a push to connect back. It sends the request to browse on the connection that comes back. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/HostBrowser.cpp`, `CHostBrowser::Browse`, `CHostBrowser::SendPush`, `CHostBrowser::OnPush`, `CHostBrowser::OnRun`, `CHostBrowser::OnDropped`. Writing. |
| R1 | Shareaza takes `/QH2`, `/PF`, `/VF`, `/UPROD`, `/UPROAVTR` and `/PCH` from the answer. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/HostBrowser.cpp`, `CHostBrowser::OnPacket`. Reading. |
| R2 | gtk-gnutella takes `/QH2` from the answer and ignores the other packets. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/bh_download.c`, `browse_data_g2_process`. Reading. |

Each row says what the cited code does at that commit. It does not say that a release sent such a packet or that the network carries it.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | To browse a node, open a TCP connection to it and ask over HTTP for the resource `/`, with the header `Accept: application/x-gnutella2`. | History. BROWSE, revision 2942, section *Handshaking*. |
| H2 | The answer is a stream of `/QH2` packets. | History. BROWSE, revision 2942, section *Response*. |
| H3 | The browsed node can also send `/VF` and `/PF` packets. They give the results a tree structure. | History. BROWSE, revision 2942, section *Tree structure*. |

## Related pages

[Answering a search](query-hit.md) describes the names inside a `/QH2`. [Downloading a file](download.md) says how to fetch a file from the list. [Asking for a user profile](user-profile.md) covers `/UPROD`. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
