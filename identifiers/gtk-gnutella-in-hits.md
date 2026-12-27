# Names that gtk-gnutella adds to a query hit

In the wiki, a query hit, `/QH2`, carries results of a search, and each `/QH2/H` in it describes one result (source QH2, revision 1659). This page covers names inside `/QH2` that gtk-gnutella's query hit writers add and that the wiki's page *QH2* does not list. The writers are `g2_build_qh2_start` and `g2_build_qh2_add`. Other children of `/QH2` are outside its topic.

## Names and payloads

Names are case-sensitive: `gtkgV` ends in a capital letter.

| ID | Path | Client | Payload | Source |
|---|---|---|---|---|
| W1 | /QH2/H/DN/P | gtk-gnutella | The path of the file's directory, relative to the shared directory | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_add`. Payload from: `src/core/share.c`, `shared_file_relative_path` |
| W2 | /QH2/gtkgV | gtk-gnutella | A binary structure that identifies the build: format version, program version, release date, build number, flags, source revision when it is known, and operating system | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/g2/build.c`, `g2_build_qh2_start` and `g2_build_add_gtkgv`. Payload from: `src/core/ggep_type.c`, `ggept_gtkgv_build` |

- **Conditions of W1.** The writer adds `P` when it writes `DN`, gtk-gnutella has stored a relative path for the file, and the setting `search_results_expose_relative_paths` is on. The setting is off by default, and a change takes full effect after a new scan of the shared files (`src/if/gnet_props.ag`, `search_results_expose_relative_paths`, at W1's commit).
- **Conditions of W2.** The writer adds `gtkgV` to a `/QH2` packet when it judges that the query came from gtk-gnutella. It also adds the child to every `/QH2` packet built through `g2_build_qh2_results` in the same file.

`g2_build_qh2_start` also adds `/QH2/UP`, which the [uptime page](node-uptime.md) records.

Each row says what the cited code writes at one commit. It does not say that a release sent the name or that the network carries it, and it does not reserve the name. All the rows are about writing.

## In the wiki

- **H1.** The page *QH2* does not list a child `gtkgV` of `/QH2`, or a child `P` of `/QH2/H/DN` (source QH2, every revision in the 2023 export).

## Related pages

[The file in a query hit](file-in-hits.md) and [what a host offers](host-offers-in-hits.md) cover names that the wiki lists. The [source catalogue](../sources.md) identifies the client, the wiki page and the export.
