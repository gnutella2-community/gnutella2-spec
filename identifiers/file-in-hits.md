# Names that describe the file in a query hit

In the wiki, `/QH2` is a query hit and `/QH2/H` describes one result in it (QH2, revision 1659). This page records names inside `/QH2/H` that describe the file itself. Other children of `/QH2` and of `/QH2/H` are outside its topic.

Each row gives a name by its full path. The slash only separates the names. Names are case-sensitive. A row records that the wiki lists the name. It makes no claim about client support.

| Path | What it describes | First listed | First described | Source |
|---|---|---|---|---|
| /QH2/H/COM | A user's comment on the file, or a rating of it | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/CT | When the file was created | 85143 of 2014-02-09 | 85144 of 2014-02-09 | QH2 |
| /QH2/H/DN | The name of the file, and its size when `/QH2/H/SZ` is absent | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/ID | A number for the file on the system that holds it | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/MD | Metadata of the file, as XML | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/PART | How much of an incomplete file is available | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/PART/MT | When an incomplete file last changed | 85129 of 2014-01-18 | 85129 of 2014-01-18 | QH2 |
| /QH2/H/SZ | The size of the file | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |
| /QH2/H/URN | A uniform resource name (URN) for the file, which can contain a hash | 1659 of 2005-03-20 | 1659 of 2005-03-20 | QH2 |

The page on [the size of a file](size-in-hits.md) gives what the wiki says about the size in `DN` and `SZ`, and what two clients' writers put there.

## How to read the revisions

- **Listed** means that the name is in the list of children of its parent. **Described** means that the page also has a section or a sentence about it.
- **First** means the earliest by timestamp among the revisions of the page *QH2* in the 2023 export. That export holds the revisions of the page in several XML `page` elements, and all of them count.
- Revision 1659 is the earliest one of that page in the export. A name can be older than the wiki: the [wiki catalogue](../archive/wiki.md#where-the-text-comes-from) says where much of the text comes from.
- The wiki page lists `MT` as a child of `/QH2/H/PART`. It does not write the full path that the table gives.

Related pages record [names for what a host offers](host-offers-in-hits.md) and [names that gtk-gnutella adds](gtk-gnutella-in-hits.md). The [source catalogue](../sources.md) identifies the page and the export.
