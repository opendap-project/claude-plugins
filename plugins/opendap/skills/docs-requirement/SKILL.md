---
name: docs-requirement
description: Add or update a requirement in an OpenDAP repository (docs/requirements/requirements.toml, or the README table where there is no TOML source). Use when the maintainers state something the project must or should achieve.
---

# Record a requirement

The format, the statuses and the tool are in the [requirements as data](https://github.com/opendap-project/tools/blob/main/documentation/docs/specs/requirements-data.md) spec (`odw req`). The rules for what a requirement may say are the contributor guide's "Docs", "Cite a source" and "Priorities" rules.

1. **Pick the repository.** A requirement goes where it is implemented: product-level requirements and interfaces between components in `t1/product`, the physical case in `t1/case`, electronics in `t1/board`, a faceplate in `t1/faceplates/<name>`, the HAT interface in `hats/standard`, and so on (a repository with component folders keeps `docs/` in each folder). If it spans components, record it in each one, scoped to that component.
2. **Only confirmed content.** Record what the maintainers stated. If something is needed but not stated, add it under `## Open questions` instead.
3. **ID.** The prefix registered for that folder in the workspace [`id-prefixes.tsv`](https://github.com/opendap-project/workspace/blob/main/id-prefixes.tsv) (where a prefix has several rows, only the one noted `new ids` takes new ones) and the next free number. Never reuse or renumber an ID: mark a dropped requirement `withdrawn` and one that belongs elsewhere `moved`, with the new ID in its note.
4. **Wording.** One testable statement: "shall" for **must**, "should" for **should**. Status `confirmed` when agreed, `draft` when the intent is agreed and the detail is open.
5. **Write it.**
   - With `requirements.toml`: add or edit the `[[block.requirement]]` record (fields in the spec), then run `odw req render docs/requirements/requirements.toml`. Never edit the rendered `README.md`.
   - Without one: edit the table in `docs/requirements/README.md`, or move the file to a TOML source first with `odw req import docs/requirements/README.md --write`.
   - A new `docs/requirements/` folder: register its prefix in `id-prefixes.tsv` and link it from `docs/README.md`.
6. **Check.** Run `odw req prefixes` and `odw req refs` from the workspace and fix what they report; the repository's pre-commit runs `odw req render --check`.
7. Context that is not a requirement (ideas, open options, background) goes under `## Context` in the same file, stating facts with their sources, never research notes, plans or commercial terms.
