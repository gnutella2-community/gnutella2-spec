# What a host offers in a query hit, `/QH2`

In the wiki, a query hit, `/QH2`, carries results of a search, and each `/QH2/H` in it describes one result (source QH2, revision 1659). This page covers names inside `/QH2` for what the host of the files offers: the state of its uploads by hit group, browsing, chat and a profile of its user. Other children of `/QH2` and of `/QH2/H` are outside its topic.

## Names

Each row gives a name by its full path. The slash only separates the names. Names are case-sensitive.

| Path | What it describes |
|---|---|
| /QH2/BH | Whether the host can be browsed |
| /QH2/BUP | Whether the profile of the host's user can be browsed |
| /QH2/H/G | The hit group of one result |
| /QH2/HG | A hit group, by number |
| /QH2/HG/SS | The upload queue, capacity and speed for a hit group |
| /QH2/PCH | Whether the host's user can be reached by private chat |
| /QH2/UPRO | A profile of the host's user |
| /QH2/UPRO/NICK | The nickname in that profile |

The names and their meanings come from the wiki page *QH2* (source QH2). [Another page](../archive/names-in-hits.md) gives the revisions that first list and describe them. A row makes no claim about client support.

## Hit groups

`/QH2/H/G` ties one result to a hit group, by the number of the group. `/QH2/HG` has the same number, and its child `/QH2/HG/SS` gives the state of the uploads for that group. A result without `/QH2/H/G` belongs to group zero (source QH2, revision 1659).

## Related pages

[The file in a query hit](file-in-hits.md) and [names that gtk-gnutella adds](gtk-gnutella-in-hits.md) cover other names inside `/QH2`. The [source catalogue](../sources.md) identifies the wiki page.
