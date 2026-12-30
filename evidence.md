# Claims and evidence

This page says how the reference states a claim and which kinds of evidence a claim can have. Read it before you rely on a page or write one.

## A page is a list of claims

Give each claim a short identifier that is local to its page, such as `F2` on the page about [ping and pong](specifications/framing.md). Other pages cite it as `framing#F2`. In a registry without such identifiers, the first cell of a row identifies it, with its source where two rows share that cell. State who acts, what is exchanged, the transport, the role, the preconditions and the known exceptions.

Attach every piece of evidence that applies. The five kinds of evidence can coexist and can disagree. Keep a disagreement visible.

| Kind of evidence | Minimum reference | What it supports |
|---|---|---|
| Source | Repository, full commit, file, symbol, direction and conditions | A code path that can be reached under the stated conditions |
| Run | Released builds, configuration, roles, transport, scenario, result and date | What happened during one controlled run |
| Interoperability | Both endpoints, an assessment that their code is independent, expected outcome and reproducible result | That a specific exchange completed as intended |
| Project documentation | Product, release, link and date | What a project reports supporting |
| History | Source key from the [source catalogue](sources.md), revision, section | What a historical author wrote |

Two labels are not kinds of evidence. *Synthetic* marks a constructed example. *Inferred* marks a conclusion drawn from other claims.

Do not let one kind of evidence stand in for another.

- A synthetic example states an expectation. Passing this repository's own check says nothing about a client.
- A source reading shows what a code path does when it is reached. It does not show what the network carries.
- One run shows what those builds did under those conditions. It does not show universal support.
- A missing dispatch case does not prove lack of support. A client may forward a packet that it never interprets.

## Citing a client's source

Name the repository, the full commit hash, the file and the symbol. Cite a symbol, not a line number. A reader can find a symbol again at a later commit, which a line number does not allow. Do not copy client code into this repository. The clients have their own licences, and a citation is enough.

## Recording a run

Use released builds, so that anyone can repeat the run. Isolate the run from the public network. Fill in a copy of the run sheet, such as [`tests/run.md`](tests/run.md). Publish only the fields that the sheet asks for.
