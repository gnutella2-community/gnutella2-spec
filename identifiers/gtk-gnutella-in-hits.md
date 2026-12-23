# Names that gtk-gnutella adds to a query hit

In the wiki, `/QH2` is a query hit and `/QH2/H` describes one result in it (QH2, revision 1659). This page covers names inside `/QH2` that gtk-gnutella's query hit writers add and that the wiki's page *QH2* does not list. The writers are `g2_build_qh2_start` and `g2_build_qh2_add`, read as the table cites them. Other children of `/QH2` are outside its topic.

## What the wiki says

- **H1.** The page *QH2* does not list a child `gtkgV` of `/QH2`, or a child `P` of `/QH2/H/DN` (source QH2, every revision in the 2023 export).

## What the writers add

Each row says what the cited code writes at one commit. It does not say that a release sent the name or that the network carries it, and it does not reserve the name. All the rows are about writing. Names are case-sensitive: `gtkgV` ends in a capital letter.

| ID | Path | Source | Writer | Payload from | Payload |
|---|---|---|---|---|---|
| W1 | /QH2/H/DN/P | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_qh2_add` | `src/core/share.c`, `shared_file_relative_path` | The path of the file's directory, relative to the shared directory |
| W2 | /QH2/gtkgV | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/core/g2/build.c`, `g2_build_qh2_start` and `g2_build_add_gtkgv` | `src/core/ggep_type.c`, `ggept_gtkgv_build` | A binary structure that identifies the build: format version, program version, release date, build number, flags, source revision when it is known, and operating system |

- **Conditions of W1.** The writer adds `P` when it writes `DN`, gtk-gnutella has stored a relative path for the file, and the setting `search_results_expose_relative_paths` is on. The setting is off by default, and a change takes full effect after a new scan of the shared files (`src/if/gnet_props.ag`, `search_results_expose_relative_paths`, at W1's commit).
- **Conditions of W2.** The writer adds `gtkgV` to a `/QH2` packet when it judges that the query came from gtk-gnutella. It also adds the child to every `/QH2` packet built through `g2_build_qh2_results` in the same file.

`g2_build_qh2_start` also adds `/QH2/UP`, which the [uptime page](node-uptime.md) records.

Related pages record names that the wiki lists: [names that describe the file](file-in-hits.md) and [names for what a host offers](host-offers-in-hits.md). The [source catalogue](../sources.md) identifies the client, the wiki page and the export.
