# Checking a file with a tree hash

A hash of a whole file says that the file is good or bad, but not which part of it is bad. A tree hash covers small pieces of the file, so a client can check each piece on its own and fetch only the bad ones again. The wiki names the tree hash TigerTree for this, and the format THEX to exchange trees (H1). This page is for the author of a client that computes such a tree, sends it or checks a file with it.

**Status.** Working description. The rules of the format come from two drafts, THEX and DIME (D1 to D6). The source claims (W1 to W8) come from reading four clients on 1 January 2027, each at a pinned commit. The example is synthetic. No run is recorded.

## How the tree is built

The hash function is [Tiger](https://www.cs.technion.ac.il/~biham/Reports/Tiger/), which gives 24 bytes. The tree is built from the bottom (D1, D2):

1. Divide the file into segments of 1024 bytes. The last one can be shorter.
2. The hash of a segment is Tiger of a byte `00` followed by the bytes of the segment. These hashes are the lowest level of the tree.
3. Take the hashes of a level in pairs, from the left. The hash above a pair is Tiger of a byte `01` followed by the two hashes.
4. A last hash without a partner goes to the level above unchanged.
5. Repeat steps 3 and 4 until one hash is left. This is the root.

An empty file has one segment without bytes. In text, a root has 39 characters of Base32, without padding.

A tree of a large file is large too: the lowest level of a file of 1 GiB has more than a million hashes. For such a file, Shareaza, gtk-gnutella and GnucDNA send only the upper levels, each with its own limit (W2, W4, W6). The lowest level that is sent decides how large the pieces are that it can check. Ten levels are enough for most files: the pieces of a file of 1 GiB are then 2 MiB (H3).

## Finding the tree

The uploader says where its tree is, in a header of its answer to a [request for the file](download.md#the-request) (H2):

```text
X-Thex-URI: /uri-res/N2X?urn:sha1:C7HBG2HDHRW4W6MKK5GIPPYSOB3RGF2R;Z3L7SN5EKX3AEKZ7XFTPXUKGZYDCJRN5VCVYT5I
```

The part before the last semicolon is the URI of the tree, and the part after it is the root. Remove spaces around the semicolon. Use the URI as it is, because each client writes its own path (W1, W3, W6, W7). Two differences matter to a reader:

- The root can be missing, with or without the semicolon (W6, W7).
- Shareaza can use the header for a list of eD2k hashes. The path then has `urn:ed2khash:` and no `urn:tree:tiger/:`, and an eD2k hash comes after the semicolon (W1). That is not a TigerTree.

The query hit holds the root too, when one of its `URN` children has a TigerTree root ([the hashes of a file](query-hit.md#the-hashes-of-a-file)).

## The request and the answer

Ask for the tree with HTTP `GET`, on the same connection as the file if it is still open. The body of the answer has one of two formats:

| Type | What the body holds | Claims |
|---|---|---|
| `application/dime` | Two records: a description in XML and the hashes | D3, W2, W4, W5, W6 |
| `application/tigertree-breadthfirst` | The hashes alone | W2, W5, W6, W8 |

Write the types that you can read in `Accept`, but be ready for both formats: in the inspected uploaders the path decides, not `Accept` (W2, W4, W6, W8). Sharelin sends the hashes alone and writes no `Content-Type` (W8). Such a body starts with the 24 bytes of the root.

An uploader must expect `Range: bytes=0-` in the request, which asks for the whole tree (W5).

The hashes are in the same order in both formats. The root comes first, and then each level from the top, from left to right. A hash that went up without a partner is in each level that it belongs to (D4).

## The two records

A DIME message is a series of records. Each starts with 12 bytes, and its numbers have the most significant byte first (D5):

| Bytes | Content |
|---|---|
| 1 | The version, 1, in the upper five bits. Then three flags: `04` for the first record, `02` for the last one, `01` for a record that the next one continues |
| 1 | The kind of the type in the upper four bits: 1 for a media type, 2 for an absolute URI. The lower four bits are 0 |
| 2 | The length of the options |
| 2 | The length of the identifier |
| 2 | The length of the type |
| 4 | The length of the data |

The options, the identifier, the type and the data follow in this order. Zero bytes fill each of them up to a multiple of four. The lengths do not count these zero bytes.

The first record has the type `text/xml` and describes the tree (D3, D6). The second has the type `http://open-content.net/spec/thex/breadthfirst` and holds the hashes. The attribute `uri` of the description is the identifier of the second record. Another record can follow (W2).

When you read the message, find the hashes by the type of their record. You do not need the description to check a file: you know its size, and the segments have 1024 bytes. When you write it, give all these attributes:

| Element | Attribute | Value |
|---|---|---|
| `file` | `size` | The size of the file in bytes |
| `file` | `segmentsize` | 1024 |
| `digest` | `algorithm` | `http://open-content.net/spec/digest/tiger` |
| `digest` | `outputsize` | 24 |
| `serializedtree` | `depth` | The number of levels that the record holds |
| `serializedtree` | `type` | `http://open-content.net/spec/thex/breadthfirst` |
| `serializedtree` | `uri` | The identifier of the second record |

The inspected clients count `depth` in two ways. A tree with the root alone has depth 1 in THEX, Shareaza, GnucDNA and Sharelin, and depth 0 in gtk-gnutella (D6, W2, W4, W6, W7). Write it as THEX does. When you read a tree, take the number of levels from the sizes instead, as the next section shows.

## Checking the tree and the file

1. **Count the levels.** The file has as many segments as its size divided by 1024, rounded up, and at least one. Each level above has half as many hashes, rounded up, until the root. Add the sizes of the levels from the root down until the sum is the number of hashes that you received.
2. **Check the root.** The first hash must be the root from the query hit.
3. **Check each level.** Each hash must be the hash of its two below, or equal to the one below if that has no partner. If one does not fit, drop the tree.
4. **Check the file.** Each hash of the lowest level that you received covers a piece of the file. The piece has 1024 bytes, doubled for each level of the file that is missing below. The last piece ends with the file. Build the tree of the piece as above, and compare its root with the hash.
5. **Fetch the bad pieces again**, from another node if there is one.

## Test values

The draft of THEX gives these roots (D1):

| File | Root |
|---|---|
| Empty | `LWPNACQDBZRYXW3VHJVCJ64QBZNGHOHHHZWCLNQ` |
| One byte `00` | `VK54ZIEEVTWNAUI5D5RDFIL37LX2IQNSTAXFKSA` |
| 1024 times the letter `A` | `L66Q4YVNAFWVS23X2HJIRA5ZJ7WXR3F26RSASFA` |
| 1025 times the letter `A` | `PZMRYHGY6LTBEH63ZWAHDORHSYTLO4LEFUIKHWY` |

## Example

The example is synthetic: it is not the output of a client. The file has 2500 bytes: 1024 times the letter `A`, 1024 times `B` and 452 times `C`. Its hashes are real, so you can use it to test your own code.

The file has three segments, so the tree has levels of three, two and one hashes. The third segment has no partner, and its hash goes up unchanged:

| Level | Hash | Covers | Bytes |
|---|---|---|---|
| 1 | 1 | The whole file | `CE D7 F9 37 A4 55 F6 02 2B 3F B9 66 FB D1 46 CE 06 24 C5 BD A8 AB 89 F5` |
| 2 | 2 | Bytes 0 to 2047 | `79 4F B4 4C 4A 82 A4 BB BD 6B 5B 55 5D CB 21 5A 02 54 70 FB 4F 46 60 21` |
| 2 | 3 | Bytes 2048 to 2499 | `9A 45 AB BF A0 3D ED 31 0C E4 8F 94 A9 DF 1A 7E 3F 86 17 E0 2E 27 35 86` |
| 3 | 4 | Bytes 0 to 1023 | `5F BD 0E 62 AD 01 6D 59 6B 77 D1 D2 88 83 B9 4F ED 78 EC BA F4 64 09 14` |
| 3 | 5 | Bytes 1024 to 2047 | `F7 2D 70 7C B3 CF F2 D1 B6 F8 97 3D 64 B4 A7 5D 1E 5B 24 AE 27 34 24 96` |
| 3 | 6 | Bytes 2048 to 2499 | `9A 45 AB BF A0 3D ED 31 0C E4 8F 94 A9 DF 1A 7E 3F 86 17 E0 2E 27 35 86` |

The uploader named the tree in the header above. The downloader at 192.0.2.1 asks the uploader at 192.0.2.7 for it. The addresses are reserved for documentation. Each line ends with a carriage return and a line feed, and an empty line ends the headers:

```text
GET /uri-res/N2X?urn:sha1:C7HBG2HDHRW4W6MKK5GIPPYSOB3RGF2R HTTP/1.1
Host: 192.0.2.7:6346
User-Agent: ExampleClient 1.0
Connection: Keep-Alive
Accept: application/dime

```

```text
HTTP/1.1 200 OK
Server: ExampleServer 1.0
Connection: Keep-Alive
Content-Type: application/dime
Content-Length: 660

```

The body has two records. The first takes 412 bytes: a header, the type and 390 bytes of XML, filled up with two zero bytes.

```text
0C 10 00 00 00 00 00 08 00 00 01 86
```

Its data is this document, with a carriage return and a line feed after each line:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE hashtree SYSTEM "http://open-content.net/spec/thex/thex.dtd">
<hashtree>
<file size="2500" segmentsize="1024"/>
<digest algorithm="http://open-content.net/spec/digest/tiger" outputsize="24"/>
<serializedtree depth="3" type="http://open-content.net/spec/thex/breadthfirst" uri="uuid:00010203-0405-0607-0809-0a0b0c0d0e0f"/>
</hashtree>
```

The second takes 248 bytes: a header, the identifier of 41 bytes, the type of 46 bytes, and the six hashes in the order of the table, 144 bytes.

```text
0A 20 00 00 00 29 00 2E 00 00 00 90
```

The [fixture](../tests/tree-hash.json) holds all the bytes of the body.

## What four clients write

Each row says what the cited code writes at the cited commit. It does not say that a release sent it.

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | As an uploader, Shareaza writes in `X-Thex-URI` the path `/gnutella/thex/v1?urn:tree:tiger/:` with the root, then `&depth=` with its setting for the number of levels, 9 by default, and `&ed2k=` with 1 or 0, then a semicolon and the root. It does so when it has the root and its setting for sharing trees is on. For a file that it is still downloading, it must have the tree too. Otherwise, if it has the eD2k hash, or for such a file the eD2k hashes of the parts, and its setting for sharing them is on, it writes the path `/gnutella/thex/v1?urn:ed2khash:` with the eD2k hash, `&ed2k=1`, a semicolon and the eD2k hash. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::SendFileHeaders`, `CUploadTransferHTTP::RequestSharedFile`, `CUploadTransferHTTP::RequestPartialFile`; `shareaza/Hashes/HashDescriptors.cpp`, `urns`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | To a request for the first path of W1, Shareaza sends `application/dime` with the two records. The tree has the number of levels that the request asks for in `depth`, or all those that it holds if that is fewer, and the root alone counts as 1. If the request has `ed2k=1` and its setting for sharing eD2k hashes is on, a last record with the type `http://edonkey2000.com/spec/md4-hashset` can follow. To a request for `/gnutella/tigertree/v3?` with a URN, it sends the hashes alone as `application/tigertree-breadthfirst`. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::OnHeadersComplete`, `CUploadTransferHTTP::RequestTigerTreeDIME`, `CUploadTransferHTTP::RequestTigerTreeRaw`; `shareaza/Buffer.cpp`, `CBuffer::WriteDIME`; `HashLib/TigerTree.cpp`, `CTigerTree::ToBytes`. Writing. |
| W3 | As an uploader, gtk-gnutella writes in `X-Thex-URI` the path `/uri-res/N2X?urn:sha1:` with the SHA-1 in Base32, a semicolon and the root. It does so when it knows the root. It leaves the header out of short answers, of answers to a further request on the same connection and, when its bandwidth is used up, of answers to a request by hash. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/uploads.c`, `upload_thex_uri_add`, `upload_http_content_urn_add`. Writing. |
| W4 | gtk-gnutella sends a tree as `application/dime` with the two records. It chooses the number of levels from the size of the file. Below 256 KiB it sends the root alone and writes `depth="0"`. It never sends more than 11 levels below the root. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/thex_upload.c`, `thex_upload_prepare_xml`, `thex_upload_prepare_tree`; `src/core/uploads.c`, `upload_request_special`; `src/core/tth_cache.c`, `tth_cache_get_tree`; `src/lib/tigertree.c`, `tt_good_depth`. Writing. |
| W5 | As a downloader, Shareaza writes `Accept: application/dime, application/tigertree-breadthfirst` in a request for a tree. gtk-gnutella writes `Accept: application/dime`. GnucDNA writes one of the two types. Shareaza and GnucDNA also write `Range: bytes=0-`. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::SendRequest`. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/downloads.c`, `download_send_request`. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownload.cpp`, `CGnuDownload::SendTigerRequest`. Writing. |
| W6 | As an uploader that has the SHA-1 and the root, GnucDNA names the tree in one of three ways, by the name of the downloader's client. To GnucDNA it writes `X-TigerTree-Path: /gnutella/tigertree/v3?urn:tree:tiger/:` with the root. To Shareaza and BearShare it writes `X-Thex-URI: /gnutella/thex/v1?urn:tree:tiger/:` with the root, without a semicolon. To others it writes the form of W3. It sends the hashes alone for the first path and DIME for the others. The lowest level has one hash for each 128 KiB, and the root alone counts as 1 in `depth`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuUpload.cpp`, `CGnuUpload::Send_HttpOK`, `CGnuUpload::Send_TigerTree`; `GnuUploadShell.cpp`, `CGnuUploadShell::ParseRequest`, `CGnuUploadShell::LoadTigerTree`; `Hash/TigerTree2.cpp`, `tt2_initTree`; `Hash/TigerTree2.h`, `TREE_RESOLUTION`. Writing. |
| W7 | As an uploader that has the tree, Sharelin writes in `X-Thex-URI` the path `/gnutella/thex/v3?urn:tree:tiger/:` with the root, then `&depth=` with the number of levels and a semicolon with nothing after it. The root alone counts as 1. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/upload/uploader_state_file.cpp`, `UploaderStateFile::process_transfer`; `src/common/tigertree.cpp`, `TigerTree::depth`. Writing. |
| W8 | Sharelin sends the hashes alone, for the path of W7 and for `/gnutella/tigertree/v3?`. It writes `Content-Length` and no `Content-Type`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/upload/uploader.cpp`, `Uploader::process_request`; `src/upload/uploader_state_tiger.cpp`, `UploaderStateTiger::process_transfer`, `UploaderStateTiger::start_transfer`; `src/common/tigertree.hpp`, `TigerTree::to_bytes`. Writing. |

## What the drafts say

The [source catalogue](../sources.md#drafts-on-tree-hashes) lists both drafts.

| ID | Claim | Kind and evidence |
|---|---|---|
| D1 | A file is divided into segments, each segment is hashed, and the hashes are combined in pairs up to one root. A byte `00` goes before the input of the hash of a segment, and a byte `01` before that of an internal hash. The draft recommends segments of 1024 bytes, and gives test values for Tiger. | History. THEX, draft 02, sections 2, 2.1, 2.3 and appendix A. |
| D2 | A hash without a sibling goes up the tree unchanged, until it has one. | History. THEX, draft 02, section 2.2. |
| D3 | The draft recommends DIME. The description in XML comes before the hashes, and the hashes should be in one record. | History. THEX, draft 02, section 3.1. |
| D4 | The hashes are in breadth-first order: the root, and then each level down to the lowest one that is sent. A hash that went up unchanged is part of each level. | History. THEX, draft 02, section 3.3. |
| D5 | A DIME record has a header of 12 bytes, and then the options, the identifier, the type and the data, each filled up with zero bytes to a multiple of four. The lengths do not count these bytes. | History. DIME, draft 02, sections 3.1 and 3.2. |
| D6 | The description gives the size of the file, the size of a segment, the hash algorithm and its output size, the number of levels that are sent, the type of the order and the URI of the hashes. The example of the draft is a tree of four levels, with the depth 4. | History. THEX, draft 02, sections 3.2 and 3.3. |

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A tree hash finds the small pieces of a file that are wrong, so that they can be repaired. For the exchange of trees the page refers to THEX. | History. TIGERTREE, revision 2862, section *Tiger-Tree Hashing*. |
| H2 | The uploader names the tree in `X-Thex-URI`, with a URI, a semicolon and the root in Base32. The URI can have any form, and can point to another node. | History. PARTIALFILE, revision 2868, section *Tree Hashes*. |
| H3 | The segments have 1024 bytes. Each client decides how many levels it stores. Ten levels give pieces of about 2 MB for a file of 1 GB, and take about 25 KB. | History. PARTIALFILE, revision 2868, section *Tree Hashes*. |
| H4 | The downloader can ask for a part of the tree with a request for a range. An uploader that does not hold this part answers as for a part of a file that it does not have. | History. PARTIALFILE, revision 2868, section *Tree Hashes*. |

## Related pages

[Downloading a file](download.md) covers the request for the file itself. [Answering a search](query-hit.md#the-hashes-of-a-file) says where the root is in a query hit. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the clients, the drafts and the wiki revisions.
