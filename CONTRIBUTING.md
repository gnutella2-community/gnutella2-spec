# Contributing

This page says what a contribution needs before review. Read the [security policy](SECURITY.md) first if your finding is a weakness.

## Give each claim its evidence

[Claims and evidence](evidence.md) defines a claim, the five kinds of evidence, how to cite a client's source and how to record a run. A pull request that adds a claim follows it.

## Put the protocol first

A page about the protocol opens with what a reader needs to write or read the packet: the bytes, the fields, the names or the steps. A statement there that rests on the wiki or another document names its source. What the clients do comes next, with the evidence. The history of the sources, such as when the wiki first listed a name, comes last. Lists that only record such history go under `archive/`.

A summary at the top of a page names the claims that it rests on, and says no more than they do.

## Register identifiers

A registry is a Markdown page whose tables have fixed columns, which `tools/check.py` reads. A row records a listing in a historical source, a definition in a client's source, or a proposal. Support claims do not belong in a registry. A proposed name is a reservation for coordination and gives no exclusive right on the network.

### Packet names

The key of a packet is its full path, such as `/X/A`. The slash is a display separator. Names are case-sensitive. A name has one to eight characters, and the registry accepts ASCII letters and digits only. The pull request that registers the first name outside that set defines how to write it.

### Vendor codes

The registry of vendor codes is [`identifiers/vendors.md`](identifiers/vendors.md). A row records one client's definition of a code at one commit, so a code can have more than one row. The registry accepts four ASCII capital letters or digits. The pull request that records the first code outside that set defines how to write it. Recording a code that a client's source already defines needs a pull request with evidence. Reserving a new one is an allocation.

### Names of programs

The names in [`archive/wiki-software.md`](archive/wiki-software.md) are names of programs, spelled as in the wiki. The rule for packet names does not apply to them.

## Choose the review route

| Change | Route |
|---|---|
| Typo, source correction, new observation or historical addition | Pull request with evidence and scope |
| Ambiguous historical meaning, with no change to the expected behaviour | Pull request that explains both readings |
| New obligation, changed meaning, incompatible interpretation or new allocation | Numbered proposal with a compatibility analysis |
| Repository process or licensing | Numbered project decision |

No amount of observed traffic creates a requirement. Recording what clients already do needs no proposal.

### Proposal states

| State | Entry condition |
|---|---|
| Draft | The problem, the scope and the proposed meaning can be reviewed. |
| Experimental | One implementation or prototype exists, with a repeatable example. The compatibility assumptions and the missing evidence are written down. |
| Accepted | Two independently written code paths interoperate in their roles. The behaviour of existing clients is tested. An independent reviewer signs off. |
| Final | The adopted text, the tests, the registry and the change log agree and link to the proposal. |
| Rejected, withdrawn or superseded | The proposal stays, with the reason and any successor. |

Two forks that share the affected code count as one implementation.

The project has no outside reviewer today. Until one takes part, a proposal can reach the state Experimental but not the state Accepted. Descriptive work does not depend on one.

## Keep these out of the repository

- The input or the steps that reach a weakness, fixed or not. See the [security policy](SECURITY.md).
- Raw captures, peer addresses, GUIDs, user content and anything else that identifies a peer or a user.
- The wiki exports, the draft of 2003 and extracts of either text. The [wiki catalogue](archive/wiki.md#rights) gives the reason.
- Addresses of wiki editors.
- Code copied from a client.

## Run the checks

Run the three commands of the section [Checks](README.md#checks) in the README. Continuous integration runs them on every pull request. When a count or a byte string changes, change the fixture or the script that produces it in the same pull request.

## Style

- Write in English, in plain declarative sentences.
- Use sentence-case headings and one name per thing.
- Write one paragraph or one table row per line. Do not wrap prose.
- Do not write two opening braces in a row, or an opening brace followed by a percent sign, in a Markdown page. The site generator reads both as template syntax.

## Licence of your contribution

You license your contribution under the licence of the path that it changes. [`LICENSES/README.md`](LICENSES/README.md) maps the paths.

## Review

Work reaches `main` through a pull request. Today one maintainer reviews and merges documented observations and records that self-review in the pull request. An adopted protocol change needs review from outside the maintainer's own project.
