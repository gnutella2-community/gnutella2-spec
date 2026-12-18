# Contributing

This page says what a contribution needs before review. Read the [security policy](SECURITY.md) first if your finding is a weakness.

## Write claims, each with its evidence

A page is a list of claims. Give each claim a short identifier that is local to its page, such as `F2` on the framing page. Other pages cite it as `framing#F2`. State who acts, what is exchanged, the transport, the role, the preconditions and the known exceptions.

Attach every piece of evidence that applies. The five kinds of evidence can coexist and can disagree. Keep a disagreement visible.

| Kind | Minimum reference | What it supports |
|---|---|---|
| History | Source key from the [source catalogue](sources.md), revision, section | What a historical author wrote |
| Project documentation | Product, release, link and date | What a project reports supporting |
| Source | Repository, full commit, file, symbol, direction and conditions | A code path that can be reached under the stated conditions |
| Run | Released builds, configuration, roles, transport, scenario, result and date | What happened during one controlled run |
| Interoperability | Both endpoints, an assessment that their code is independent, expected outcome and reproducible result | That a specific exchange completed as intended |

Two labels are not kinds of evidence. *Synthetic* marks a constructed example. *Inferred* marks a conclusion drawn from other claims.

Do not let one kind of evidence stand in for another.

- A synthetic example states an expectation. Passing this repository's own check says nothing about a client.
- A source reading shows what a code path does when it is reached. It does not show what the network carries.
- One run shows what those builds did under those conditions. It does not show universal support.
- A missing dispatch case does not prove lack of support. A client may forward a packet that it never interprets.

### Citing a client's source

Name the repository, the full commit hash, the file and the symbol. Cite a symbol, not a line number. A reader can find a symbol again at a later commit, which a line number does not allow. Do not copy client code into this repository. The clients have their own licences, and a citation is enough.

### Recording a run

Use released builds, so that anyone can repeat the run, in isolation from the public network. Fill in a copy of the run sheet, such as [`tests/run.md`](tests/run.md). Publish only the fields that the sheet asks for.

## Register identifiers by their full path

The key of a packet is its full path, such as `/X/A`. The slash is a display separator. Names are case-sensitive. A name has one to eight characters, and the registry accepts ASCII letters and digits only. The pull request that registers the first name outside that set defines how to write it.

A registry is one Markdown table with fixed columns, which `tools/check.py` reads. A row records where a name is listed or proposed. Support claims do not belong in a registry. A proposed name is a reservation for coordination and gives no exclusive right on the network.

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

The project has no outside reviewer today. Until one takes part, no proposal passes the state Experimental. Descriptive work does not depend on one.

## Keep these out of the repository

- The input or the steps that reach a weakness, fixed or not. See the [security policy](SECURITY.md).
- Raw captures, peer addresses, GUIDs, user content and anything else that identifies a peer or a user.
- The wiki exports and extracts of wiki text, until their rights and their editors' privacy are reviewed.
- Addresses of wiki editors.
- Code copied from a client.

## Run the checks

```sh
python3 -I tools/check.py
python3 -I tools/check_docs.py
npx --yes markdownlint-cli2@0.25.0
```

Continuous integration runs the same checks on every pull request and builds the site. When a count or a byte string changes, change the fixture or the script that produces it in the same pull request.

## Style

- Write in English, in plain declarative sentences.
- Use sentence-case headings and one name per thing.
- Write one paragraph or one table row per line. Do not wrap prose.
- Do not write two opening braces in a row, or an opening brace followed by a percent sign, in a Markdown page. The site generator reads both as template syntax.

## Licence of your contribution

You license your contribution under the licence of the path that it changes. [`LICENSES/README.md`](LICENSES/README.md) maps the paths.

## Review

Work reaches `main` through a pull request. Today one maintainer reviews and merges documented observations and records that self-review in the pull request. An adopted protocol change needs review from outside the maintainer's own project.
