# Downloading a file

A query hit says which node has a file and how the file is identified. The file itself does not travel through the hubs. The node that wants it opens a TCP connection to the node that has it, and asks for it with HTTP, as in Gnutella (H1). This page covers the request, the answer, the wait in a queue, files that a node has only in part, downloading from several nodes at once, and the check of the bytes at the end.

On this page, the downloader is the node that wants the file, and the uploader is the node that has it.

**Status.** Working description. The examples are synthetic. The source claims come from reading five clients on 30 December 2026, W10 to W16 from reading four of them again on 1 January 2027, and W17 to W20 from reading two of them on 2 January 2027, each at a pinned commit. No run is recorded.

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

The four inspected uploaders write `X-Queue` in slightly different forms (W2, W4, W6, W8). A comma separates the keys, sometimes followed by a space. Shareaza and Sharelin add an `id`. A reader should ignore the keys that it does not know.

The place belongs to the connection. To keep it, the downloader does three things (H9):

- It leaves the connection open.
- It sends the request again after `pollMin` and before `pollMax`.
- It asks for the same file. It can ask for another range of it.

Any time between the two will do, but leave some seconds before `pollMax`, so that the request arrives in time. With `pollMin=60` and `pollMax=120`, Shareaza sends it after 112 seconds (W17).

When its turn comes, the next request gets a normal answer, 200 or 206.

A 503 without `X-Queue` gives no place. Wait at least one minute before you ask the same uploader again (H7). The uploader can ask for a longer wait in the header `Retry-After`:

```text
Retry-After: 300
```

The number is in seconds. [HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3) also allows a date there, but Shareaza and gtk-gnutella write seconds (W19, W20). As an uploader, write seconds too. As a downloader without a place, wait for the time that the header gives, and for at least one minute. With a place, follow `pollMin` and `pollMax`: an answer that gives a place can have `Retry-After` too (W20).

## A file that the uploader has only in part

A node can offer the parts of a file that it has already received. Such an uploader names them in its answers (H10):

```text
X-Available-Ranges: bytes 0-499,800-999
```

The numbers are positions in the whole file, and both ends are included. In the wiki, an answer 200, 206 or 503 without this header means that the uploader has the whole file. An uploader with a part answers only requests with `Range`. If it can give nothing of the range, it answers 503 (H10).

A comma separates two ranges, sometimes followed by a space (W13 to W15). The list can be incomplete. When it does not fit, gtk-gnutella names some of its ranges, and gives the number of bytes that it has in another header, `X-Available: bytes 1000`. In a busy answer it writes only that header (W14). Read `X-Available` as the sign of a file in part. In an answer with bytes, gtk-gnutella writes neither header if it closes the connection afterwards, so such an answer does not prove that it has the whole file. When it does not have the first byte of the range, it answers 416 (W14). Begin each request inside a range that the source has named.

## Other nodes with the same file

The two nodes can tell each other about more sources of the file, in headers of the request and of the answer. A downloader with more sources can [fetch a part from each](#downloading-from-several-nodes-at-once). The headers have several names and forms (H11, W1, W10 to W12):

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

## Downloading from several nodes at once

Use a separate connection for each source, and ask each of them for a different part of the file with `Range`. The wiki pages that this page cites give no rule for dividing a file. These steps are advice, and W13 to W16 say what four clients do:

1. **Take only sources of the same file.** The hash and the size must be the same. The name can differ.
2. **Open one connection to each source,** and do not download more than one file at a time from it (H7). Set a limit for the number of sources that send at the same time.
3. **Keep a list of the bytes:** those that you have, with the source of each, those that you asked for, and those that are free. Give each source a free part. When its answer ends, the bytes that did not arrive are free again, unless you asked another source for them too.
4. **Ask for parts of a moderate size,** such as 512 KiB. If you have [a tree hash](tree-hash.md#checking-the-tree-and-the-file), let the parts fit its pieces: a part holds whole pieces, or whole parts make up one large piece.
5. **Look at the ranges in each answer.** A source that is still downloading can have more to give each time. A small first request brings its list early (H15). Ask it first for parts that few other sources have. Otherwise take the free parts in random order, so that nodes with a part of the file have different parts to give each other.
6. **Go on with the other sources while one lets you wait.** Keep [your place in its queue](#waiting-in-a-queue). Each request that you repeat can be the one that gets the bytes, so choose its range anew each time. Take a free part, or the end of a part that another source is still sending if none is free.
7. **Give the rest of a part to another source** when its source stops or is much slower than the others. HTTP cannot shorten an answer that has begun. If the first source is still sending, close its connection when it reaches the bytes that another one brings.
8. **Check each piece** when it is complete, if you have the tree. Fetch a bad piece again, from another source if there is one. At the end, [check the whole file](#checking-the-file).

### Example with three sources

The example is synthetic. The file has 2097152 bytes, and the downloader asks for parts of 524288 bytes. The node at 192.0.2.7 has the whole file, and so has the one at 203.0.113.5, which is busy. The node at 198.51.100.4 is still downloading the file, and its answers have `X-Available-Ranges: bytes 0-1048575`.

| Step | Source | `Range` of the request | Answer | Bytes that arrive |
|---|---|---|---|---|
| 1 | 192.0.2.7 | `bytes=1048576-1572863` | 206 | 1048576 to 1572863 |
| 2 | 198.51.100.4 | `bytes=0-524287` | 206 | 0 to 524287 |
| 3 | 203.0.113.5 | `bytes=1572864-2097151` | 503, with a place in the queue | None |
| 4 | 198.51.100.4 | `bytes=524288-1048575` | 206 | 524288 to 1048575 |
| 5 | 192.0.2.7 | `bytes=1572864-2097151` | 206 | 1572864 to 1772863, then the connection closes |
| 6 | 203.0.113.5 | `bytes=1772864-2097151` | 206 | 1772864 to 2097151 |

Steps 1 to 3 start together. The answer in step 2 is the first to bring the ranges of 198.51.100.4. In step 5 the last part is free again, because 203.0.113.5 has sent none of it. Step 6 is the next request on the connection of step 3, between `pollMin` and `pollMax`. This time 203.0.113.5 has a free place, and the downloader asks it for the bytes that are still missing. It then has each byte once.

## Checking the file

Compute the SHA-1 of the complete file and compare it with the one from the hit. A hash of the whole file does not say which part is wrong. A tree hash can: it covers small pieces of the file, and its root covers them all (H12). To find a wrong piece, get the tree, check it against the root from the hit, and compare the hashes of the pieces.

The uploader can say where its tree is, with the header `X-Thex-URI` (H13). [Checking a file with a tree hash](tree-hash.md) describes the tree, the request for it and the check, with an example.

## Example

The exchange is synthetic: it is not the output of a client. It goes on from [the example of a query hit](query-hit.md#example). The node at 192.0.2.7 has the file `example.txt` of 1000 bytes, and is firewalled. The downloader at 192.0.2.1 sent it [a push](push.md#example), and the node opened a connection. The addresses are reserved for documentation, and the SHA-1 is invented. Each line ends with a carriage return and a line feed. An empty line ends the headers.

```mermaid
%% id: two-ranges
sequenceDiagram
  accTitle: The download of a file in two ranges
  accDescr: On an open TCP connection, the downloader asks for the first 500 bytes of a file of 1000 bytes. If the uploader has no free place, it can put the request in its queue. The downloader then waits for more than 60 and less than 120 seconds, and repeats the request. The uploader then sends the 500 bytes. The downloader asks for the other 500 on the same connection, and checks the whole file.
  participant D as Downloader
  participant U as Uploader
  Note over D,U: A TCP connection is open, here after a push
  D->>U: GET by SHA-1, Range: bytes=0-499
  opt The uploader has no free place, and queues the request
    U->>D: 503 with X-Queue, pollMin=60, pollMax=120
    Note over D: Waits for more than 60 seconds<br>and less than 120
    D->>U: The same request
  end
  U->>D: 206, bytes 0-499/1000
  D->>U: GET by SHA-1, Range: bytes=500-999
  U->>D: 206, bytes 500-999/1000
  Note over D: Puts the two parts together<br>and checks the SHA-1 of the 1000 bytes
```

**Diagram.** Worked example, synthetic: no file was transferred, and the SHA-1 is invented, so no check of it took place. The exchange is HTTP over one direct TCP connection ([H1](#what-the-wiki-says)), and each request names the file by its hash ([H3](#what-the-wiki-says)). The answers with a part are those of [H5](#what-the-wiki-says), and the second request on the same connection is that of [H6](#what-the-wiki-says). The frame marked *opt* needs a downloader that supports queues and an uploader that puts the request in its queue ([H8](#what-the-wiki-says), [H9](#what-the-wiki-says)).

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

Each row says what the cited code writes or does at the cited commit. It does not say that a release sent it. A row is not the whole request or answer.

| ID | Claim | Kind and evidence |
|---|---|---|
| W1 | As a downloader, when Shareaza builds the path itself, it uses a hash by default, and also when the hit gave no index. It takes the first hash that it has, in this order: SHA-1, TigerTree root, eD2k, MD5, BitTorrent. Otherwise it writes `/get/`, the index and the name. By default it writes HTTP/1.1 with `Host`. It always writes `Connection: Keep-Alive`, `Range` and `X-Queue: 0.1`, and also `X-Features: g2/1.0` when Gnutella2 is on. In a request for the file it can write `X-Content-URN` with the hashes that it has. When its setting for sharing sources is on, it can name other sources in `Alt-Location` to an uploader that it knows to support Gnutella2, and in `X-Alt` to others. In `Alt-Location` it writes a URL, a space and a time. In `X-Alt` it writes an address and a port. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::SendRequest`; `shareaza/QueryHit.cpp`, `CQueryHit::Resolve`; `shareaza/ShareazaFile.cpp`, `CShareazaFile::GetURL`; defaults in `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W2 | As an uploader, Shareaza writes `206 OK` with `Content-Range: bytes=`, the first byte, the last byte and the size, or `200 OK` for the whole file. When it queues a request, it writes `503 Busy Queued` and `X-Queue` with `position`, `length`, `limit`, `pollMin`, `pollMax` and `id`, the name of the queue in quotation marks. By default the two times are 45 and 120 seconds, multiplied by one to five with the position. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::OpenFileSendHeaders`, `CUploadTransferHTTP::QueueRequest`; `shareaza/Settings.cpp`, `CSettings::Load`. Writing. |
| W3 | As a downloader, gtk-gnutella writes the path that it stored for the source, if it has one. Otherwise it asks by SHA-1, or with `/get/`, the index and the name when it has no SHA-1. It writes HTTP/1.1 with `Host`, and `Accept-Encoding: deflate`. When it knows the size of the file and has not marked the server as one without HTTP/1.1, it writes `Range` with both ends, except when it asks for the whole file. It writes `X-Queue: 1.1`, or `0.1` to a server with its mark `DLS_A_FAKE_G2`. To a server with that mark, or one that it knows as Gnutella2 only, it writes `X-Features: g2/1.0`. It writes the SHA-1 in Base32. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/downloads.c`, `download_send_request`; `src/core/parq.c`, `parq_download_add_header`. Writing. |
| W4 | As an uploader, gtk-gnutella writes `Content-Range: bytes`, a space, the first byte, the last byte and the size, when it sends a part. To a queued downloader that sent version 0.1 of `X-Queue`, it writes `position`, `length`, `limit`, `pollMin` and `pollMax`, with a comma and a space between them. In a short answer it leaves out `length` and `limit`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/uploads.c`, `upload_http_content_range_add`; `src/core/parq.c`, `parq_upload_add_headers`, `parq_upload_add_old_queue_header`. Writing. |
| W5 | As a downloader on Gnutella2, GnucDNA asks by SHA-1 when it has one, and otherwise with `/get/`, the index and the name. It writes HTTP/1.1 with `Host`, `User-Agent`, `Listen-IP`, `Connection: Keep-Alive`, `X-Queue: 0.1`, `X-Features: g2/1.0`, and the SHA-1 in `Content-URN`. It writes `Range` with both ends when it has chosen a part. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownload.cpp`, `CGnuDownload::SendRequest`. Writing. |
| W6 | As an uploader, GnucDNA writes `200 OK` or `206 Partial Content`, in both cases with `Content-Range: bytes`, a space, the first byte, the last byte and the size. When it is busy, its status line is `HTTP 503 Upload Slots Full`, without the version. If the downloader asked for a queue and has a place in it, it adds `X-Queue` with `position`, `length`, `limit`, `pollMin=30` and `pollMax=60`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuUpload.cpp`, `CGnuUpload::Send_HttpOK`, `CGnuUpload::Send_HttpBusy`; `GnuUploadQueue.h`, `MAX_POLL`. Writing. |
| W7 | As a downloader, Sharelin writes the path that it stored for the source, or asks by SHA-1. It writes HTTP/1.1 with `Range`, `Host`, `Connection: Keep-Alive`, `X-Features: g2/1.0`, `User-Agent`, `Listen-IP`, `X-Queue: 0.1` and `X-Nick`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/download/fetcher.cpp`, `Fetcher::assign_task`; `src/download/downloader.cpp`, `Downloader::fetch`, `Downloader::compose_common_headers`. Writing. |
| W8 | As an uploader, Sharelin writes `200 OK`, or `206 Partial content` with `Content-Range: bytes=`, the first byte, the last byte and the size. When it queues a request, it writes `503 Busy queued` and `X-Queue` with `position`, `length`, `limit`, `pollMin`, `pollMax` and `id`. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/upload/uploader_state_file.cpp`, `UploaderStateFile::process_transfer`; `src/upload/uploader.cpp`, `Uploader::process_queued`; `src/g2queueinfo.cpp`, `QueueInfo::Header`. Writing. |
| W9 | When Quazaa builds the URL of a file from a hit, it writes `/uri-res/N2R?` and the first hash of the hit. A search for `GET` in its source finds no code that writes a request. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhit.cpp`, `CQueryHit::resolveURLs`. Writing. |
| W10 | Shareaza writes an entry of `Alt-Location` as a URL, a space and a time like `2027-01-01T12:00Z`, and puts a comma and a space between two entries. In `X-Alt` and `X-NAlt` it writes an address, a colon and a port, with a comma alone between two entries. It writes these headers as a downloader, and as an uploader of a file that it is still downloading. In a request it can write the same header twice. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DownloadWithSources.cpp`, `CDownloadWithSources::GetSourceURLs`, `CDownloadWithSources::GetTopFailedSources`; `shareaza/ShareazaFile.cpp`, `CShareazaFile::GetURL`; `shareaza/Shareaza.cpp`, `TimeToString`; `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::SendRequest`; `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::RequestPartialFile`, `CUploadTransferHTTP::SendFileHeaders`. Writing. |
| W11 | gtk-gnutella writes `X-Alt` and `X-Nalt`, with a comma and a space between two entries. In `X-Alt` it writes an address, and the port if it is not 6346. It can divide a header over several lines, each further line with a tab at its start: in a request to gtk-gnutella, and in an answer to any client but BearShare. The first entry can be `tls=8`. To a node that stated the feature `fwalt`, it can write `X-Falt` with a GUID in 32 hexadecimal digits, and then a port and an address, and the addresses of push proxies, if it knows them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/dmesh.c`, `dmesh_alternate_location`, `dmesh_entry_compact`, `dmesh_fwalt_string`; `src/lib/header.c`, `header_fmt_append_full`; `src/core/downloads.c`, `download_send_request`; `src/core/uploads.c`, `upload_http_content_urn_add`. Writing. |
| W12 | GnucDNA writes `X-Alt` and `X-NAlt`, with an address, a colon and a port in each entry, and a comma and a space between two entries. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownloadShell.cpp`, `CGnuDownloadShell::GetAltLocHeader`, `CGnuDownloadShell::GetNaltLocHeader`; `Common.cpp`, `IPv4toStr`. Writing. |
| W13 | As a downloader of a file whose size it knows, Shareaza writes a range of at most 128 KiB until the connection has brought some bytes of the file, and then of at most 512 KiB, or of one and a half times the size of a piece of the tree if that is more. It does not apply these limits to a source that it has marked as one that closes its connections. The sizes are its defaults. By default it also opens no further connection for a file while 10 connections are downloading it. Its setting for the speed of the connection can change this number. When every missing part that the source has is already requested, it can ask for a share of one of them, by the speeds of the two sources. As an uploader of a file that it is still downloading, it writes `X-Available-Ranges: bytes`, a space and the ranges, with a comma alone between two of them. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::StartNextFragment`, `CDownloadTransferHTTP::SendRequest`; `shareaza/DownloadTransfer.cpp`, `CDownloadTransfer::ChunkifyRequest`; `shareaza/DownloadWithTiger.cpp`, `CDownloadWithTiger::GetPossibleFragments`, `CDownloadWithTiger::GetFragment`; `shareaza/DownloadWithTransfers.cpp`, `CDownloadWithTransfers::StartTransfersIfNeeded`; `shareaza/DownloadWithFile.cpp`, `CDownloadWithFile::GetAvailableRanges`; `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::RequestPartialFile`, `CUploadTransferHTTP::SendFileHeaders`; defaults in `shareaza/Settings.cpp`, `CSettings::Load`, `CSettings::OnChangeConnectionSpeed`. Writing. |
| W14 | As a downloader, gtk-gnutella usually divides the missing bytes by the number of sources that are sending or have it in a queue, and chooses a part of that size, but by default of at least 512 KiB and at most 1 MiB. The part is smaller when fewer bytes are free there, and the range can start a little before it. When no part is free, it can ask for the second half of a part that a slower source is sending. As an uploader of a partial file, it writes `X-Available-Ranges: bytes`, a space and the ranges, with a comma and a space between two of them. It does so when it keeps the connection open, in an answer with bytes and in an answer 416, which it gives when it cannot send the start of the range. When the ranges do not all fit, it writes some of them, and the number of bytes that it has in `X-Available: bytes`. In a busy answer it writes `X-Available` alone. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/fileinfo.h`, `fi_alive_count`; `src/core/fileinfo.c`, `fi_chunksize`, `file_info_find_hole`, `file_info_find_available_hole`, `fi_find_aggressive_candidate`, `file_info_available_ranges`, `file_info_available`; `src/core/downloads.c`, `download_pick_chunk`, `download_pick_available`, `download_send_request`; `src/core/uploads.c`, `upload_http_content_urn_add`, `upload_request_for_shared_file`, `upload_send_error`; `src/core/http.c`, `http_send_status`; defaults in `src/if/gnet_props.ag`, `dl_minchunksize`, `dl_pipeline_maxchunksize`. Writing. |
| W15 | As a downloader, GnucDNA divides a file into parts of 512 KiB and asks each source for the rest of one part. When no part that the source has is free, it can close the connection to the slowest source, if the new one is faster, and ask the new one for the rest of that part. As an uploader of a partial file, it writes `X-Available-Ranges: bytes`, a space and the ranges, with a comma alone between two of them. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuDownload.cpp`, `CGnuDownload::GetStartPos`, `CGnuDownload::SendRequest`; `GnuDownloadShell.h`, `DOWNLOAD_CHUNK_SIZE`; `GnuDownloadShell.cpp`, `CGnuDownloadShell::CreatePartList`, `CGnuDownloadShell::AvailableRangesCommaSeparated`; `GnuUpload.cpp`, `CGnuUpload::Send_HttpOK`, `CGnuUpload::Send_HttpBusy`. Writing. |
| W16 | As a downloader, Sharelin asks each source for at most 128 KiB at a time. It leaves out the bytes that it is fetching from another source. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/download/range_destribute.cpp`, `RangeDestribute::select_range`, `RangeDestribute::find_range`, `RangeDestribute::find_random_range`, `RangeDestribute::rebuild_cache`; `src/download/fetcher.cpp`, `Fetcher::assign_task`; `src/download/downloader.cpp`, `Downloader::fetch`. Writing. |
| W17 | As a downloader with a place in a queue, Shareaza sends the request again on the same connection. With its default settings, and with `pollMin=60` and `pollMax=120` in each answer, it does so 112 seconds after it has read the answer, 8 seconds before `pollMax`. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::OnHeaderLine` for `X-Queue`, `CDownloadTransferHTTP::OnHeadersComplete`, `CDownloadTransferHTTP::ReadFlush`, `CDownloadTransferHTTP::OnRun`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |
| W18 | After an answer that says busy and gives no place, Shareaza as a downloader usually waits ten minutes or longer by default before it tries the source again. It can use the time in `Retry-After` instead. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/DownloadTransferHTTP.cpp`, `CDownloadTransferHTTP::OnHeaderLine` for `Retry-After`, `CDownloadTransferHTTP::OnRun`, `CDownloadTransferHTTP::OnDropped`; `shareaza/Settings.cpp`, `CSettings::Load`. Reading. |
| W19 | As an uploader, Shareaza writes `Retry-After` in seconds: 30 with the page that says that it is busy, 60 when it cannot give the requested range of a file that has just been downloaded and is being moved, and 3600 in an answer that it gives while it is not connected or while the network of the request is off. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/UploadTransferHTTP.cpp`, `CUploadTransferHTTP::SendResponse`, `CUploadTransferHTTP::RequestPartialFile`, `CUploadTransferHTTP::SendDefaultHeaders`, `CUploadTransferHTTP::IsNetworkDisabled`. Writing. |
| W20 | As an uploader, gtk-gnutella writes `Retry-After` in seconds in its answer to a request that it has queued. When the answer also has `X-Queue` with `pollMin`, the two numbers are the same. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/parq.c`, `parq_upload_add_headers`, `parq_upload_add_retry_after_header`, `parq_upload_add_old_queue_header`. Writing. |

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
| H15 | The page suggests that a downloader begins with a short range, because the answer then tells it which ranges the uploader has. | History. PARTIALFILE, revision 2868, section *Sample negotiation*. |

## Related pages

[Answering a search](query-hit.md) gives the hit that starts a download. [Asking a node to connect back](push.md) covers a firewalled uploader. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the clients and the wiki revisions.
