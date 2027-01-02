# Metadata in searches and results

Metadata are the properties of a file, such as its title, its artist or its length. A query can ask for them, and a result can carry them. Both use a small XML document. This page covers that document, the places where it travels, and the rules that decide whether a file matches.

**Status.** Working description. The examples are synthetic. The source claims come from reading four clients on 30 December 2026, each at a pinned commit. No run is recorded.

## The document

The document has two levels (H1):

```xml
<audios xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="http://www.limewire.com/schemas/audio.xsd">
  <audio title="River at night" artist="Example Band" seconds="214"/>
</audios>
```

- **The root** has the name of the kind of file in the plural. Its attribute `xsi:noNamespaceSchemaLocation` gives the address of the schema, the list of properties that this kind of file can have.
- **The entry** inside it has the name in the singular. Its attributes are the properties, which the wiki calls members. A member can also be an element inside the entry (H4).

The XML header, `<?xml version="1.0"?>`, is optional in a query and in the metadata of one result (H1, H2). The examples of the wiki do not declare the prefix `xsi`. Declare it, as above, because XML namespaces require it.

## Common schemas

The address of a schema works as a name: two documents have the same schema when their addresses are the same. This table comes from the schema files of Shareaza (S1). The last column has the members whose type in these files is a whole or a decimal number. A year has a type of its own.

| Kind of file | Root | Entry | Address of the schema | Some members with text | Members with a number |
|---|---|---|---|---|---|
| Music and other sound | `audios` | `audio` | `http://www.limewire.com/schemas/audio.xsd` | `title`, `artist`, `album`, `genre` | `seconds`, `bitrate`, `sampleRate`, `channels` |
| Video | `videos` | `video` | `http://www.limewire.com/schemas/video.xsd` | `title`, `series`, `director`, `language` | `minutes`, `width`, `height`, `frameRate`, `partNumber`, `partCount` |
| Picture | `images` | `image` | `http://www.shareaza.com/schemas/image.xsd` | `title`, `author`, `subject` | `width`, `height` |
| Program | `applications` | `application` | `http://www.shareaza.com/schemas/application.xsd` | `title`, `version`, `company` | |
| Archive | `archives` | `archive` | `http://www.shareaza.com/schemas/archive.xsd` | `title`, `comments`, `keywords` | |
| Book | `books` | `book` | `http://www.limewire.com/schemas/book.xsd` | `title`, `author`, `publisher` | `edition`, `pages`, `length`, `width`, `height` |
| Document | `wordprocessings` | `wordprocessing` | `http://www.shareaza.com/schemas/wordProcessing.xsd` | `title`, `author`, `subject` | `pages` |

## Where metadata travel

| Place | Child | What it holds | Claims |
|---|---|---|---|
| A query | `/Q2/MD` | The criteria: one document with the members that are sought | H1 |
| One result | `/QH2/H/MD` | The metadata of this file | H2 |
| One or more results of one packet | `/QH2/MD` | One or more documents, each with its XML header. Each entry has the attribute `index`, the number of its `/QH2/H` among all those of the packet, counted from 0 | H3 |

- `/QH2/MD` puts files with the same schema in one document. For two pictures, the document has the root `images` and two `image` entries, with `index="0"` and `index="1"`.
- A query can say with [`/Q2/I`](search.md#the-query-q2) which kinds of information it wants. With this child, put `MD` in the list to get metadata. Without it, a node sends them if it can ([search#H7](search.md#what-the-wiki-says)).
- The payload is a [string](data-types.md#strings).

**The form of an entry differs.** In the wiki, the metadata of one result have the root and the address of the schema (H2). For a file of their own, Shareaza and GnucDNA write the entry alone in `/QH2/H/MD` (W1, W2). So a reader needs to recognise both forms. When there is no address, the name of the entry is what identifies the schema.

## How a file matches

If the query has a `/Q2/URN`, only its URNs count, and the metadata do not ([search#H6](search.md#what-the-wiki-says)). Otherwise, the wiki has these steps for the node that has the file (H4, H5):

1. **Compare the schemas.** Metadata can be compared only when the file and the query have the same schema. A file that has metadata of another schema does not match.
2. **Compare each member of the criteria** with the same member of the file. All of them have to match. If the file does not have the member, it does not match.
3. **Ignore the other members** of the file.

A member with text follows [the query language](search.md#the-query-language), as `/Q2/DN` does. A member with a number has one of these forms (H5):

| In the criteria | The number of the file |
|---|---|
| `214` | Is 214 |
| `180-300` | Is 180 or more, and 300 or less |
| `200-` | Is 200 or more |
| `-200` | Is 200 or less |

- The words of `/Q2/DN` can be sought in the metadata of a file too. The wiki advises to look only in members that describe the file, such as the title, and to list these members for each schema (H6). Shareaza has such a list (S3).
- The cited wiki pages do not say what to do with a file that has no metadata. They also do not say whether a file has to match both `DN` and `MD` when a query has the two.
- A result can lie outside the criteria. By default, Shareaza chooses its files by the schema and the words of the query, not by each member (S2, S3). A searcher that wants exact results compares them again with its criteria.
- Before the query reaches the node, a hub can look up the words of the metadata in [a query hash table](query-hash-tables.md#what-a-hub-does-with-the-tables).

## Example

Over TCP, a searcher seeks music with the word `river` in the title and a length from 180 to 300 seconds. A node has such a file. The packets are synthetic: they are not the output of a client, and the GUIDs, the hash and the file are invented. The node is at 203.0.113.9, an address reserved for documentation.

| ID | Packet | Bytes in the packet | Text in `MD` |
|---|---|---|---|
| V1 | `/Q2` | 210 | `<audios xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.limewire.com/schemas/audio.xsd"><audio title="river" seconds="180-300"/></audios>` |
| V2 | `/QH2` | 327 | `<audios xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.limewire.com/schemas/audio.xsd"><audio title="River at night" artist="Example Band" seconds="214"/></audios>` |

In V2, the result has the name `track07.mp3`, in which the word does not occur. The metadata make it match. The file has 5136000 bytes.

These other criteria are compared with the same file. The table shows only the entry. The root is the one of the entry in [the table of schemas](#common-schemas).

| ID | Criteria | Match | Why |
|---|---|---|---|
| V3 | `<audio title="river"/>` | Yes | The word is in the title. The other members of the file do not count |
| V4 | `<audio title="river" seconds="180-300"/>` | Yes | Both members match: 214 lies between 180 and 300 |
| V5 | `<audio seconds="200-"/>` | Yes | 214 is at least 200 |
| V6 | `<audio seconds="-200"/>` | No | 214 is more than 200 |
| V7 | `<audio title="river -night"/>` | No | The title has the excluded word |
| V8 | `<audio title="river" album="lights"/>` | No | The file has no `album` |
| V9 | `<video title="river"/>` | No | The schema is another one |

V5 and V6 show the rule for numbers alone. A query for other nodes also needs a word that is not excluded ([search#H8](search.md#what-the-wiki-says)).

The [fixtures](../tests/metadata.json) hold V1 and V2 with their bytes, names and payloads, and V3 to V9 with their results. `tools/check.py` compares them with the page and applies the rules to the file.

## What the inspected clients do

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | The schema files of Shareaza have the addresses, the names of the root and of the entry, and the members that the table of schemas gives. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `Schemas/audio.xsd`, `Schemas/video.xsd`, `Schemas/image.xsd`, `Schemas/application.xsd`, `Schemas/archive.xsd`, `Schemas/book.xsd`, `Schemas/wordProcessing.xsd`. |
| S2 | For a file of its own, Shareaza first compares the schemas, when the query and the file both have one. If the schema of the file is neither that of the query nor one that it extends, the file does not match. Shareaza then compares each member of the schema that the query gives with the same member of the file. If the file has no value for the member, this comparison fails. A number is compared with the forms that start with a number: `X`, `X-Y` and `X-`. The comparison of members decides whether the file matches only when the setting `Search.SchemaTypes` is off. By default it is on, and the words decide (S3). | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QuerySearch.cpp`, `CQuerySearch::Match`, `CQuerySearch::MatchMetadata`, `CQuerySearch::NumberMatch`; `shareaza/SchemaMember.cpp`, `CSchemaMember::GetValueFrom`; `shareaza/Settings.cpp`, `Search.SchemaTypes`. |
| S3 | For a file of its own, Shareaza joins the text of `/Q2/DN` and the values of the indexed members of `/Q2/MD`. When `/Q2/DN` has text and Shareaza knows the schema of the file, it seeks these words in the members that the descriptor of the schema marks for general searches, one member at a time. It also seeks them in the name of the file, with the folders below the shared folder. One member or the name has to satisfy all the words. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QuerySearch.cpp`, `CQuerySearch::BuildWordList`, `CQuerySearch::Match`, `CQuerySearch::MatchMetadataShallow`; `shareaza/SharedFile.cpp`, `CLibraryFile::GetSearchName`; `shareaza/Schema.cpp`, `CSchema::GetIndexedWords`; `shareaza/SchemaMember.cpp`, `CSchemaMember::LoadDescriptor`. |
| W1 | For a file in its library, Shareaza writes in `/QH2/H/MD` the entry alone, without the root, the address of the schema or the XML header. It does so when the file has metadata and the query wants them. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/LocalSearch.cpp`, `CLocalSearch::AddHitG2`; `shareaza/SharedFile.cpp`, `CLibraryFile::SetMetadata`. Writing. |
| W2 | GnucDNA writes the entry alone in `/QH2/H/MD`, with the members that have a value. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuSchema.cpp`, `CGnuSchema::AttrMaptoNetXML`; `G2Protocol.cpp`, `CG2Protocol::Encode_QH2`. Writing. |
| R1 | GnucDNA recognises the kind of file by the name of the entry, which it compares with the names in its schemas. In `/QH2/MD`, it takes the number of the result from `index`. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuMeta.cpp`, `CGnuMeta::MetaIDfromXml`, `CGnuMeta::ParseMeta`. Reading. |
| R2 | gtk-gnutella takes the name of the first element of `/Q2/MD` as the kind of file that is sought. The names that it knows are all in the singular, such as `audio`, `video` and `image`. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/node.c`, `g2_node_intuit_media_type`, `g2_q2_md`. Reading. |
| R3 | To choose where to send a query without a URN, g2cd takes words from the values of the attributes in `/Q2/MD`. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `G2QHT.c`, `g2_qht_search_drive`. Reading. |

Each row says what the cited code does at that commit. It does not say that a release sent such metadata or that the network carries them. The pages on [searching](search.md#what-the-inspected-clients-write) and on [query hits](query-hit.md#what-the-inspected-clients-write) say which clients write `MD` in each packet.

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | `/Q2/MD` holds an XML document whose schema has to be the one of the files that can match. The XML header is optional. The document has the plural and singular form of the Gnutella metadata schemas. All its text values are in the simple query language. | History. Q2, revision 85149, section */Q2/MD*. |
| H2 | `/QH2/H/MD` describes one object, in the same form. A node should send it if it was requested and is available. The XML header is optional. | History. QH2, revision 85152, section */QH2/H/MD*. |
| H3 | `/QH2/MD` is another way to deliver metadata. It holds one or more documents, each starting with a header, so that similar objects share one. The attribute `index` of each singular entry gives the number of the `/QH2/H`, counted from zero. The block is compatible with the one of Gnutella1. | History. QH2, revision 85152, section */QH2/MD*. |
| H4 | Metadata can be compared only under the same schema, and an object with metadata of another schema does not match. Each member, an attribute or an element, is compared on its own. A member that is only in the criteria makes the match fail. A member that is only in the object is ignored. Text members use the simple query language, and numeric members use ranges. | History. LANGUAGE, revision 1660, section *Metadata Searching*. |
| H5 | A number alone has to match exactly. `X-Y` is a range that includes both ends, `X-` means X or more, and `-X` means X or less. | History. LANGUAGE, revision 1660, section *Numeric Range Matching*. |
| H6 | The text of `/Q2/DN` can be matched against metadata, but not against members that do not directly describe the object. The page favours a list, kept by the client, of the members that a general search covers in each schema. | History. LANGUAGE, revision 1660, section *Generic Matching on Metadata*. |

## Related pages

[Searching through hubs](search.md) covers the query and its text. [Answering a search](query-hit.md) covers the other children of a result. [Telling a hub what a node shares](query-hash-tables.md) says how words choose the way of a query. [Claims and evidence](../evidence.md) defines the kinds of evidence, and the [source catalogue](../sources.md) identifies the wiki pages and the clients.
