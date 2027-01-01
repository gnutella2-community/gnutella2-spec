# Downloading a file

A query hit says which node has a file and how the file is identified. The file itself does not travel through the hubs. The node that wants it opens a TCP connection to the node that has it, and asks for it with HTTP, as in Gnutella (H1). This page covers the request, the answer, the wait in a queue, files that a node has only in part, and the check of the bytes at the end.

On this page, the downloader is the node that wants the file, and the uploader is the node that has it.

**Status.** Working description. The examples are synthetic. The source claims come from reading five clients on 30 December 2026, and W10 to W12 from reading three of them again on 1 January 2027, each at a pinned commit. No run is recorded.

## The steps

1. **Take the address and the hash from the hit.** An empty `/QH2/H/URL` says that the node has the file itself ([query-hit#H7](query-hit.md#what-the-wiki-says)). Its address is in `/QH2/NA`, and a hash of the file is in `/QH2/H/URN` ([answering a search](query-hit.md#the-results)).
2. **Open a TCP connection** to that address. If the uploader is firewalled and you can accept connections, [ask it to connect back](push.md). Read its [push handshake](push.md#the-push-handshake) first, and then use the connection that it opened.
3. **Send a request** for the file or for a part of it.
4. **Read the answer.** It brings the bytes, or says that the uploader is busy or cannot give them.
5. **Go on with the next part** on the same connection, until you have the whole file (H6).
6. **Check the bytes** against the hash from the hit.

## The request

The request is an HTTP `GET`. It names the file by its hash (H3, [query-hit#H7](query-hit.md#what-the-wiki-says)):

```text
/uri-res/N2R?urn:sha1:IBAUEQ2EIVDEOSCJJJFUYTKOJ5IFCUST
```

The text after `urn:sha1:` is the SHA-1 in Base32 (W3): 32 characters, without padding (H4). `/QH2/H/URN` holds the same 20 bytes in binary, after the string `sha1` and a zero byte, or as the first hash of a `bp` ([the hashes of a file](query-hit.md#the-hashes-of-a-file)).

The wiki also shows the older path of Gnutella, `/get/`, an index, a slash and the name of the file (H2). Shareaza, gtk-gnutella and GnucDNA can write both paths. These three and Sharelin can ask by hash (W1, W3, W5, W7).

These headers matter most:

| Header | What it says | Claims |
|---|---|---|
| `Host` | The address of the uploader. HTTP/1.1 requires it | H2 |
| `Range: bytes=0-499` | The bytes that the downloader wants. The first byte of the file is 0, and both ends are included. The end can be missing: `bytes=500-` | H5 |
| `Connection: Keep-Alive` | Leave the connection open for the next request. HTTP/1.1 does so without this header too | H6 |
| `User-Agent` | The name and the version of the client | H2 |
| `X-Queue: 0.1` | The downloader can wait in a queue | H8 |

A node must ignore the headers that it does not know (H6). HTTP/1.1 is recommended (H1).

## The answer

| Status | What it means | Claims |
|---|---|---|
| 200 | The whole file follows, also when you asked for a part | H5 |
| 206 | A part of the file follows. `Content-Range` says which part | H5 |
| 503 | The uploader is busy, or cannot give this part now | H7, H8, H10 |
| 404 | The uploader gives no file at this path | H2, H10 |

Treat any other status as a refusal. HTTP has 416, for example, for [a range that cannot be given](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.17).

`Content-Length` gives the number of bytes that follow the empty line. Read all of them, also after a 503, before you send the next request on the connection. After an answer with `Connection: close`, the next request needs a new connection, or a new push if the uploader is firewalled. In a 206 answer, `Content-Range` gives the first byte, the last byte and the size of the whole file. Compare it with what you asked for: an uploader that has only a part of the file can choose another range inside the one that you requested (H10).

Two details differ between the inspected clients:

- After `Content-Range: bytes`, [HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.4) and the wiki have a space, as gtk-gnutella and GnucDNA write it (H5, W4, W6). Shareaza and Sharelin write an equals sign (W2, W8). Write the space, and accept both.
- The text after the status number is not fixed. Use the number alone.

## Waiting in a queue

An uploader that has no free place for a transfer answers 503. When the downloader sent `X-Queue: 0.1`, it can also give the downloader a place in its queue. The answer then has an `X-Queue` header with keys, all of them optional (H8, H9):

| Key | What it says |
|---|---|
| `position` | The place of the request in the queue. 1 is the next to be served |
| `length` | The number of requests in the queue |
| `limit` | The number of transfers at the same time |
| `pollMin` | The number of seconds to wait at least before the next request |
| `pollMax` | The number of seconds after which the place is lost |

The place belongs to the connection. To keep it, the downloader does three things (H9):

- It leaves the connection open.
- It sends the request again after `pollMin` and before `pollMax`.
- It asks for the same file. It can ask for another range of it.

When its turn comes, the next request gets a normal answer, 200 or 206.

A 503 without `X-Queue` gives no place. Wait at least one minute before you ask the same uploader again (H7).

The four inspected uploaders write the header in slightly different forms (W2, W4, W6, W8). A comma separates the keys, sometimes followed by a space. Shareaza and Sharelin add an `id`. A reader should ignore the keys that it does not know.

## A file that the uploader has only in part

A node can offer the parts of a file that it has already received. Such an uploader names them in its answers (H10):

```text
X-Available-Ranges: bytes 0-499,800-999
```

The numbers are positions in the whole file, and both ends are included. In the wiki, an answer 200, 206 or 503 without this header means that the uploader has the whole file. An uploader with a part answers only requests with `Range`. If it can give nothing of the range, it answers 503 (H10).

## Other nodes with the same file

The two nodes can tell each other about more sources of the file, in headers of the request and of the answer. A downloader with more sources can fetch different parts of the file from each. The headers have several names and forms (H11, W1, W10 to W12):

| Header | What an entry holds | Example of an entry |
|---|---|---|
| `X-Alt` | The address and the port of a source. Without a port, it is 6346 | `192.0.2.9:6346` |
| `Alt-Location` | A whole URL, a space and a time in UTC. The URL usually has the hash in it | `http://192.0.2.9:6346/uri-res/N2R?urn:sha1:IBAUEQ2EIVDEOSCJJJFUYTKOJ5IFCUST 2027-01-01T12:00Z` |
| `X-NAlt` | The address and the port of a node that the sender reports as not working | `192.0.2.44:6346` |
| `X-Falt` | The GUID of a firewalled source in hexadecimal. Its port and address, in this order, and the addresses of its push proxies can follow, each after a semicolon | `101112131415161718191a1b1c1d1e1f;6346:192.0.2.9;198.51.100.4:6346` |

A comma separates two entries, sometimes followed by a space. Shareaza writes a comma inside a URL as `%2C` (W10). The wiki also has the name `X-Gnutella-Alternate-Location`. The names of HTTP headers are the same in upper and lower case: gtk-gnutella writes `X-Nalt`.

When you write, use `Alt-Location` for a node that you know to support Gnutella2, as Shareaza does, and `X-Alt` for others (W1). Write the port in each entry.

When you read, accept both. The same header can occur more than once, so read all of them (W10). A line that starts with a space or a tab continues the header before it: gtk-gnutella divides a long header in this way (W11). Skip an entry that you cannot parse, such as the `tls=8` that gtk-gnutella can put before the addresses (W11). `X-Alt` has no hash in it, so ask the new source for the hash of the same file. An entry is only a hint. The node may be gone, and the bytes that it sends need [the same check](#checking-the-file) as those of any other source.

The wiki also keeps a proposal of 2003 for exchanging such sources with a time limit. It says that no client had implemented it (H14).

## Checking the file

Compute the SHA-1 of the complete file and compare it with the one from the hit. A hash of the whole file does not say which part is wrong. A tree hash can: it covers small pieces of the file, and its root covers them all (H12). To find a wrong piece, get the tree, check it against the root from the hit, and compare the hashes of the pieces.

The uploader can say where its tree is, with the header `X-Thex-URI` (H13). [Checking a file with a tree hash](tree-hash.md) describes the tree, the request for it and the check, with an example.

## Example

The exchange is synthetic: it is not the output of a client. It goes on from [the example of a query hit](query-hit.md#example). The node at 192.0.2.7 has the file `example.txt` of 1000 bytes, and is firewalled. The downloader at 192.0.2.1 sent it [a push](push.md#example), and the node opened a connection. The addresses are reserved for documentation, and the SHA-1 is invented. Each line ends with a carriage return and a line feed. An empty line ends the headers.

The downloader asks for the first half of the file:

```text
GET /uri-res/N2R?urn:sha1:IBAUEQ2EIVDEOSCJJJFUYTKOJ5IFCUST HTTP/1.1
Host: 192.0.2.7:6346
User-Agent: ExampleClient 1.0
Connection: Keep-Alive
Range: bytes=0-499
X-Queue: 0.1

```

If the uploader is busy, it can put the request in its queue. There is one other request before it:

```text
HTTP/1.1 503 Busy Queued
Server: ExampleServer 1.0
Connection: Keep-Alive
X-Queue: position=2,length=3,limit=4,pollMin=60,pollMax=120
Content-Length: 0

```

The downloader leaves the connection open. After 60 seconds, and before 120 have passed, it sends the same request again. This time there is a free place:

```text
HTTP/1.1 206 Partial Content
Server: ExampleServer 1.0
Connection: Keep-Alive
Content-Type: text/plain
Content-Range: bytes 0-499/1000
Content-Length: 500

```

The first 500 bytes of the file follow the empty line. The downloader then asks for `bytes=500-999` on the same connection, puts the two parts together and checks the SHA-1 of the 1000 bytes.

## What five clients write

Each row says what the cited code writes at the cited commit. It does not say that a release sent it. A row is not the whole request or answer.

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | As a downloader, Shareaza builds the path from a hash by default, and also when the hit gave no index. It uses the first hash that it has, in this order: SHA-1, TigerTree root, eD2k, MD5, BitTorrent. Otherwise it writes `/get/`, the index and the name. By default it writes HTTP/1.1 with `Host`. It always writes `Connection: Keep-Alive`, `Range` and `X-Queue: 0.1`, and also `X-Features: g2/1.0` when Gnutella2 is on. It writes `X-Content-URN` with the hashes that it has. When its setting for sharing sources is on, it can name other sources in `Alt-Location` to an uploader that it knows to support Gnutella2, and in `X-Alt` to others. In `Alt-Location` it writes a URL, a space and a time. In `X-Alt` it writes an address and a port. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::SendRequest`; `shareaza/QueryHit.cpp`, `CQueryHit::Resolve`; `shareaza/ShareazaFile.cpp`, `CShareazaFile::GetURL`; defaults in `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | As an uploader, Shareaza writes `206 OK` with `Content-Range: bytes=`, the first byte, the last byte and the size, or `200 OK` for the whole file. When it queues a request, it writes `503 Busy Queued` and `X-Queue` with `position`, `length`, `limit`, `pollMin`, `pollMax` and `id`, the name of the queue in quotation marks. By default the two times are 45 and 120 seconds, multiplied by one to five with the position. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::OpenFileSendHeaders`, `CUploadTransferHTTP::QueueRequest`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W3 | As a downloader, gtk-gnutella writes the path that it stored for the source, if it has one. Otherwise it asks by SHA-1, or with `/get/`, the index and the name when it has no SHA-1. It writes HTTP/1.1 with `Host`, and `Accept-Encoding: deflate`. When it knows the size of the file and has not marked the server as one without HTTP/1.1, it writes `Range` with both ends, except when it asks for the whole file. It writes `X-Queue: 1.1`, or `0.1` to a server with its mark `DLS_A_FAKE_G2`. To a server with that mark, or one that it knows as Gnutella2 only, it writes `X-Features: g2/1.0`. It writes the SHA-1 in Base32. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/downloads.c`, `download_send_request`; `src/core/parq.c`, `parq_download_add_header`. Writing. |
| W4 | As an uploader, gtk-gnutella writes `Content-Range: bytes`, a space, the first byte, the last byte and the size, when it sends a part. To a queued downloader that sent version 0.1 of `X-Queue`, it writes `position`, `length`, `limit`, `pollMin` and `pollMax`, with a comma and a space between them. In a short answer it leaves out `length` and `limit`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/uploads.c`, `upload_http_content_range_add`; `src/core/parq.c`, `parq_upload_add_headers`, `parq_upload_add_old_queue_header`. Writing. |
| W5 | As a downloader on Gnutella2, GnucDNA asks by SHA-1 when it has one, and otherwise with `/get/`, the index and the name. It writes HTTP/1.1 with `Host`, `User-Agent`, `Listen-IP`, `Connection: Keep-Alive`, `X-Queue: 0.1`, `X-Features: g2/1.0`, and the SHA-1 in `Content-URN`. It writes `Range` with both ends when it has chosen a part. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownload.cpp`, `CGnuDownload::SendRequest`. Writing. |
| W6 | As an uploader, GnucDNA writes `200 OK` or `206 Partial Content`, in both cases with `Content-Range: bytes`, a space, the first byte, the last byte and the size. When it is busy, its status line is `HTTP 503 Upload Slots Full`, without the version. If the downloader asked for a queue and has a place in it, it adds `X-Queue` with `position`, `length`, `limit`, `pollMin=30` and `pollMax=60`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuUpload.cpp`, `CGnuUpload::Send_HttpOK`, `CGnuUpload::Send_HttpBusy`; `GnuUploadQueue.h`, `MAX_POLL`. Writing. |
| W7 | As a downloader, Sharelin writes the path that it stored for the source, or asks by SHA-1. It writes HTTP/1.1 with `Range`, `Host`, `Connection: Keep-Alive`, `X-Features: g2/1.0`, `User-Agent`, `Listen-IP`, `X-Queue: 0.1` and `X-Nick`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/download/fetcher.cpp`, `Fetcher::assign_task`; `src/download/downloader.cpp`, `Downloader::fetch`, `Downloader::compose_common_headers`. Writing. |
| W8 | As an uploader, Sharelin writes `200 OK`, or `206 Partial content` with `Content-Range: bytes=`, the first byte, the last byte and the size. When it queues a request, it writes `503 Busy queued` and `X-Queue` with `position`, `length`, `limit`, `pollMin`, `pollMax` and `id`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/upload/uploader_state_file.cpp`, `UploaderStateFile::process_transfer`; `src/upload/uploader.cpp`, `Uploader::process_queued`; `src/g2queueinfo.cpp`, `QueueInfo::Header`. Writing. |
| W9 | When Quazaa builds the URL of a file from a hit, it writes `/uri-res/N2R?` and the first hash of the hit. A search for `GET` in its source finds no code that writes a request. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhit.cpp`, `CQueryHit::resolveURLs`. Writing. |
| W10 | Shareaza writes an entry of `Alt-Location` as a URL, a space and a time like `2027-01-01T12:00Z`, and puts a comma and a space between two entries. In `X-Alt` and `X-NAlt` it writes an address, a colon and a port, with a comma alone between two entries. It writes these headers as a downloader, and as an uploader of a file that it is still downloading. In a request it can write the same header twice. | Source. SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7`, `shareaza/DownloadWithSources.cpp`, `CDownloadWithSources::GetSourceURLs`, `CDownloadWithSources::GetTopFailedSources`; `shareaza/ShareazaFile.cpp`, `CShareazaFile::GetURL`; `shareaza/Shareaza.cpp`, `TimeToString`; `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::SendRequest`; `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::RequestPartialFile`, `CUploadTransferHTTP::SendFileHeaders`. Writing. |
| W11 | gtk-gnutella writes `X-Alt` and `X-Nalt`, with a comma and a space between two entries. In `X-Alt` it writes an address, and the port if it is not 6346. It can divide a header over several lines, each further line with a tab at its start: in a request to gtk-gnutella, and in an answer to any client but BearShare. The first entry can be `tls=8`. To a node that stated the feature `fwalt`, it can write `X-Falt` with a GUID in 32 hexadecimal digits, and then a port and an address, and the addresses of push proxies, if it knows them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/dmesh.c`, `dmesh_alternate_location`, `dmesh_entry_compact`, `dmesh_fwalt_string`; `src/lib/header.c`, `header_fmt_append_full`; `src/core/downloads.c`, `download_send_request`; `src/core/uploads.c`, `upload_http_content_urn_add`. Writing. |
| W12 | GnucDNA writes `X-Alt` and `X-NAlt`, with an address, a colon and a port in each entry, and a comma and a space between two entries. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownloadShell.cpp`, `CGnuDownloadShell::GetAltLocHeader`, `CGnuDownloadShell::GetNaltLocHeader`; `Common.cpp`, `IPv4toStr`. Writing. |

## What the wiki says

The wiki calls the transfer of files no core part of Gnutella2, and quotes texts written for Gnutella. Of the claims below, those from DOWNLOAD and PARTIALFILE come from such texts.

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | A file is transferred over a direct connection between the two nodes, with HTTP, basically as in Gnutella. HTTP/1.1 is recommended, and HTTP/1.0 can be used. A node must support requests for a range and connections that stay open. | History. DOWNLOAD, revision 1662, section *2.8.1 Normal File Transfer*. |
| H2 | The path is `/get/`, the index of the file, a slash and the name, encoded as in a URL. An error 404 can answer it. The examples have the headers `User-Agent`, `Host`, `Connection` and `Range`. HTTP/1.1 requires `Host`. | History. DOWNLOAD, revision 1662, section *2.8.1 Normal File Transfer*. |
| H3 | An uploader that supports requests by hash can offer a file at `/uri-res/N2R?urn:sha1:` with the hash of the complete file. | History. PARTIALFILE, revision 2868, sections *Partial File Transfer* and *Sample negotiation*. |
| H4 | A URN names a file by a hash of its content. The page shows a SHA-1 as `urn:sha1:` with 32 characters, and a TigerTree root as `urn:tree:tiger:` with 39. | History. URN, revision 2864, section *Examples:*. |
| H5 | `Range` gives the first and the last byte that the downloader wants, and either can be missing. The answer is 206 with `Content-Range: bytes`, a space, the first byte, the last byte and the size of the file. An answer 200 brings the whole file. `Content-Length` gives the number of bytes that follow. | History. DOWNLOAD, revision 1662, section *2.8.1 Normal File Transfer*. |
| H6 | The connection stays open after a transfer, unless `Connection: close` says otherwise. The downloader can then ask for another range or another file, even before the transfer has ended. Unknown headers must be ignored. | History. DOWNLOAD, revision 1662, section *2.8.1 Normal File Transfer*. |
| H7 | A busy uploader can answer 503. The downloader can try again, at most once a minute for each source. It should not download more than one file at a time from the same source. | History. DOWNLOAD, revision 1662, sections *2.8.1 Normal File Transfer* and *2.8.3 Busy Servents*. |
| H8 | A downloader that supports queues sends `X-Queue: 0.1`. If there is no free place, the uploader puts the request at the end of its queue and answers 503 with `X-Queue` and the keys `position`, `length`, `limit`, `pollMin` and `pollMax`. Each key is optional. A request that does not fit in the queue gets a normal 503. | History. XQUEUE, revision 1666, sections *Design* and *Keys*. |
| H9 | A downloader keeps its place by keeping the connection and by sending the request again, not before `pollMin` and not after `pollMax`, both in seconds. Each request can have another range. A request for a different file moves it to the end of the queue. When a place is free, the answer is a normal one. After a completed part, the downloader can ask for one more part without losing its place. | History. XQUEUE, revision 1666, sections *Design* and *Keys*. |
| H10 | An uploader with a part of a file answers only requests with `Range`. It names the parts that it has in `X-Available-Ranges`. Without this header, an answer 2xx or 503 means that it has the whole file. It can choose any range inside the requested one, so the first byte can differ from the requested one. If it can give no part of the range, it answers 503. To a downloader that goes on asking for the same range, it can answer 404. | History. PARTIALFILE, revision 2868, section *Partial File Transfer*. |
| H11 | Other sources of a file go in the header `X-Gnutella-Alternate-Location`. The sample exchange has `X-Alt` with addresses, some with a port, in the request. | History. PARTIALFILE, revision 2868, sections *How to find the location of partial files* and *Sample negotiation*. |
| H12 | A tree hash covers small pieces of a file, so that a wrong piece can be found and repaired. The root is one hash for the whole tree. | History. TIGERTREE, revision 2862, section *Tiger-Tree Hashing*. |
| H13 | The header `X-Thex-URI` gives the URI of the tree, a semicolon and the root in Base32. The tree has the format of THEX. | History. PARTIALFILE, revision 2868, section *Tree Hashes*. |
| H14 | A proposal of June 2003 gives each exchanged source a time limit. The page says that no client implements it. | History. SOURCEEXCHANGE, revision 1678, sections *Status* and *What's different?*. |

## Related pages

[Answering a search](query-hit.md) gives the hit that starts a download. [Asking a node to connect back](push.md) covers a firewalled uploader. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the clients and the wiki revisions.
