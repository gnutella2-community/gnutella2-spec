# Common data types

Many packets hold the same kinds of value: an integer, a time, a node address, a GUID or a string. This page gives the bytes of each kind. The page about a packet says what its values mean. The forms come from the wiki (H1 to H5).

**Status.** Working description. The byte examples are synthetic. No run is recorded.

## The types

| Type | Bytes | Claims |
|---|---|---|
| Integer | As many as the packet's page says, for example 2, 4 or 8 | H1 |
| Integer of variable length | As many as the value needs | H2 |
| Node address | For IPv4, four bytes for the address, then two for the port | H3 |
| GUID | 16 | H4 |
| String | The text in UTF-8, then a zero byte | H5 |

## Integers and times

An integer has the byte order of the outermost packet. The order is little-endian, unless the [byte-order flag](packet-structure.md#the-control-byte) of that packet is set (H1). Write little-endian and leave the flag clear: [two inspected clients do not take a packet with the flag set](packet-structure.md#what-four-clients-do-with-the-byte-order-flag).

These numbers are big-endian, also when the flag is clear:

- the number that marks the missing parts in [the extended acknowledgement](udp-header.md#the-extended-acknowledgement) of a datagram, which is not in a packet
- the release date and the build number in [`/QH2/gtkgV`](query-hit.md#names-that-clients-add)
- the numbers in the DIME records of [a tree hash](tree-hash.md#the-two-records), which travel over HTTP

Some tables say that GnucDNA copies a value as it is in memory. For an integer or a port, that is little-endian on x86. The bytes of an IPv4 address and of a GUID keep their order.

An integer of variable length leaves out the zero bytes at its most significant end. A value below 256 then takes one byte, and a value up to 65535 two (H2 gives the limit as 65536). Two examples are the uptime in `/LNI/UP` ([neighbour-information#H2](neighbour-information.md#what-the-wiki-says)) and the time in `/QH2/H/CT` ([query-hit#H12](query-hit.md#what-the-wiki-says)).

A time is an integer too: the UNIX time, which counts the seconds since 1970-01-01 00:00:00 UTC. In `/QA/TS` and `/KHL/TS` it has 32 bits ([search#H12](search.md#what-the-wiki-says), [neighbour-information#H6](neighbour-information.md#what-the-wiki-says)).

## Node addresses

A node address joins an IP address and a port. In the IPv4 form, the four bytes of the address have the order in which you write them. The byte order of the packet applies to the port only (H3). Some children can leave the port out, and their pages say so ([search#H11](search.md#what-the-wiki-says), [search#H12](search.md#what-the-wiki-says)).

The wiki says that an address that does not have six bytes belongs to another address family (H3). So do not assume six bytes. When a field of fixed size always follows the address, count from the end of the payload. In `/KHL/CH`, a time takes the last four bytes ([neighbour-information#H6](neighbour-information.md#what-the-wiki-says)). In `/Q2/UDP`, a query key of 32 bits follows the address ([search#H4](search.md#what-the-wiki-says)).

The wiki gives no form for IPv6 (H3). The pages about [a query hit](query-hit.md#what-the-inspected-clients-write) and [a push](push.md#what-the-inspected-clients-write) give the longer forms that inspected clients write there.

## GUIDs

A GUID is a sequence of 16 bytes that is meant to be unique. A node has one (H4), and so has each search ([search#H3](search.md#what-the-wiki-says)). The byte order of the packet does not change it.

## Strings

The zero byte marks the end of a string. It can be left out when the string ends the payload: the length of the payload then gives the end (H5). When something follows the string, as the hash does in [`/QH2/H/URN`](query-hit.md#the-hashes-of-a-file), the zero byte is needed to find it.

## Examples

The bytes are synthetic: they are not the output of a client. The address is reserved for documentation. The integers are little-endian.

| ID | Value | Type | Bytes |
|---|---|---|---|
| V1 | 1000 | Integer of 32 bits | `E8 03 00 00` |
| V2 | 1000 | Integer of variable length | `E8 03` |
| V3 | 2026-01-01 00:00:00 UTC | Time of 32 bits | `00 B9 55 69` |
| V4 | 192.0.2.1, port 6346 | Node address | `C0 00 02 01 CA 18` |
| V5 | `example`, with something after it | String | `65 78 61 6D 70 6C 65 00` |
| V6 | `example`, at the end of a payload | String | `65 78 61 6D 70 6C 65` |

The [fixtures](../tests/data-types.json) hold the same bytes. `tools/check.py` builds the bytes from the values and compares them with the fixtures and the page.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | Integers of more than one byte have the byte order of the topmost packet. Little-endian is the default, and big-endian can be selected. | History. DATATYPES, revision 85128, section *Multi-Byte Integers*. |
| H2 | An encoding of variable length leaves out the extra zero bytes. It suits values that are usually small. A value below 256 takes one byte, and larger ones up to 65536 take two. | History. DATATYPES, revision 85128, section *Multi-Byte Integers*. |
| H3 | A node address consists of a physical address and a port, and its length depends on the address family. For IPv4 it has four bytes for the address and two for the port, and the byte order affects only the port. IPv6 addresses are longer, and the page does not define them. An address that does not have six bytes is of another family. | History. DATATYPES, revision 85128, section *Network/Node Addresses*. |
| H4 | GUIDs identify nodes on the network, and are written as an array of 16 bytes. | History. DATATYPES, revision 85128, section *GUIDs*. |
| H5 | Strings are in UTF-8 and end with a zero byte. The zero byte is not required when the string reaches the end of the payload. | History. DATATYPES, revision 85128, section *Strings*. |

## Related pages

[The structure of a packet](packet-structure.md) covers the bytes around a payload. [Vendor codes](../identifiers/vendors.md) lists the four-byte codes that name the software of a node. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki page.
