# Claude Plugins

Claude Code plugin marketplace for OpenDAP repositories.

Every OpenDAP repository enables the `opendap` plugin in its `.claude/settings.json`. Claude Code offers to install it the first time you trust the repository folder.

## Plugins

- `opendap`: project conventions for contributors.
  - `/opendap:docs-requirement` records a requirement in `docs/requirements/` (`odw req`).
  - `/opendap:docs-adr` records a decision in `docs/adr/` (`odw docs adr`).
  - `/opendap:licensing-check` checks REUSE licensing against the license policy (`odw license check`).
  - `/opendap:hardware-export` generates and validates a component's `export/` folder (`odw component validate`).
  - `/opendap:electronics-fab-package` builds a KiCad project's fab and assembly package locally (`odw pcb fab`).
  - A `PreToolUse` hook blocks `git commit --no-verify` and commits in clones without `pre-commit install`; it says on stderr what to run instead. Its tests (`plugins/opendap/tests`, standard library only) run in pre-commit. Each test module removes every `GIT_*` variable a pre-commit hook exports before it runs git (the [toolkit rule](https://github.com/opendap-project/tools#tests-never-inherit-a-hooks-git-variables)); `odw audit` flags a test file that does not.

Skills are named `<domain>-<task>`, the domain being the root or discipline the skill serves. Each one is a short procedure: it calls the tools (`odw <tool>`) that do the work and points to the specification or convention it applies (the workspace `CONTRIBUTING.md`, the component export contract, the license policy) instead of copying it. `plugins/opendap/tests/test_skills.py` checks the names, the front matter, the length and that every `/opendap:` reference in this repository names a skill that exists.

## Install manually

```sh
claude plugin marketplace add opendap-project/claude-plugins
claude plugin install opendap@opendap
```

## Accepted RFCs recorded here

This repository has no `docs/`, so it records here the outcome of each accepted RFC that changes it.

- [RFC 0003](https://github.com/opendap-project/rfcs/blob/main/text/0003-blackbird-os.md): no skill or hook names the operating system by its former name.
- [RFC 0008](https://github.com/opendap-project/rfcs/blob/main/text/0008-repository-restructure.md): this repository is unchanged; its paths and links follow the new layout (the export skill points to the component export contract in `tools`).
- [RFC 0009](https://github.com/opendap-project/rfcs/blob/main/text/0009-odapkit.md), with the command named `odw` by its amendment: the skills run the maintainers' tools as `odw <tool>` (`odw req`, `odw docs adr`, `odw license check`, `odw component validate`, `odw pcb fab`).
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): this repository keeps its name and is its own root; the contributor commands are `/opendap:<domain>-<task>` (`/opendap:docs-requirement`, `/opendap:electronics-fab-package`), checked by `plugins/opendap/tests/test_skills.py`.

## License

This repository follows the [REUSE](https://reuse.software) layout: license texts live in `LICENSES/` and `REUSE.toml` maps each path to its license.

- Default: **GNU GPL v3.0 or later** (`GPL-3.0-or-later`)
- Markdown files (including skills): **Creative Commons Attribution-ShareAlike 4.0** (`CC-BY-SA-4.0`)

Copyright © 2026 The OpenDAP Project.
