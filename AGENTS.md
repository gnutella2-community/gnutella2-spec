# Gnutella2 Protocol Reference

This repository is a community reference for Gnutella2 interoperability: sources, descriptions of what clients do, and proposals. It holds documents, test fixtures and small check scripts. `README.md` says what the project is for. `evidence.md` and `CONTRIBUTING.md` hold the rules for content.

These instructions are for anyone, human or agent, who changes the repository.

## Branches and pull requests

- Work in a git worktree of your own, `.worktrees/<task>` (git-ignored), on a branch of your own:
  `git fetch origin && git worktree add --no-track -b <branch> .worktrees/<task> origin/main`.
- Work reaches `main` through a pull request. `.repository-policy.yaml` states this.
- Once a pull request is handed over for review, push nothing more to it. A follow-up is a new pull request.
- Use conventional commits: `docs:`, `test:`, `ci:`, `chore:`, `fix:`, `feat:`. Keep commits atomic.

## Public texts

Everything pushed here is public, and GitHub keeps pushed commits reachable. This covers pages, commit messages, pull request texts, issues and comments.

- No text describes the input that reaches a weakness of a client or of the protocol, or the steps, whether or not it is fixed. `SECURITY.md` names the private route.
- `CONTRIBUTING.md` lists what is never committed, such as raw captures and the wiki exports.
- Read a new text beside the pages and the history that are already public. Texts that are harmless one by one can say more together.

## Content rules

`evidence.md` and `CONTRIBUTING.md` are the authority. The rules that are easiest to break are these.

- A claim never gains strength in passing. A synthetic example, a source reading, one run and an interoperability result are different kinds of evidence. Do not turn "the inspected writers produce" into "the network carries".
- Cite a client's source by repository, full commit, file and symbol. Do not copy its code.
- A run uses released builds, in isolation, and publishes only the fields that its sheet asks for.
- A registry row records a listing, a definition in a client's source, or a proposal. It never records support.
- Each thing has one name. Use it everywhere.
- A page about the protocol gives the protocol first, then what the clients do, then the history. `CONTRIBUTING.md` says how.

## Checks

Run the three commands of the section [Checks](README.md#checks) in the README before you commit, from the repository root.

- A change to a fixture, to a registry, to the client table of `sources.md` or to a page under `archive/`, `identifiers/` or `specifications/` must keep `tools/check.py` passing. Before you rely on a rule of the script, change the page so that it breaks the rule, see the script fail, and undo the change.
- A count on a page must be true at the commit that lands it. `sources.md` gives the command that reproduces the export counts, and `archive/wiki.md` the one for its table.
- The Python scripts use the standard library only. Keep them that way. The diagrams need the Node.js packages of `tools/diagrams`, which its lock file pins.
- A diagram shows what the page already says, and adds no claim. `CONTRIBUTING.md` says how to write one.
- GitHub Actions are pinned by commit hash, with the version in a comment.
- A new page gets a line in `_data/navigation.yml`, the menu of the site.
- The site is a Jekyll view of the same Markdown files. Do not add front matter or generator-specific markup to a page. `_config.yml` names `CONTRIBUTING.md`, which the site generator would otherwise leave out.
