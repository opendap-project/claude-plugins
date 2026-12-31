---
name: licensing-check
description: Check and fix REUSE licensing in an OpenDAP repository against the project's license policy. Use after adding files or folders, or before committing.
---

# Check licensing (REUSE)

The license policy is data: the workspace's [`templates/licensing.toml`](https://github.com/opendap-project/workspace/blob/main/templates/licensing.toml), which the contributor guide's "Licensing" rule states in words. The tool is `odw license` ([licensing check](https://github.com/opendap-project/tools/blob/main/workspace/docs/specs/license.md)).

1. Run `odw license check --json` in the repository root. It runs `reuse lint` and checks every `REUSE.toml` annotation against the policy. If it stops with `licensing.reuse_not_found`, tell the user to install the host tools (`public/tools/env/setup.sh`) and stop; do not install anything without asking.
2. Fix what it reports:
   - `licensing.reuse-lint`, "missing licenses": add the license text to `LICENSES/` from <https://github.com/spdx/license-list-data> (`text/<id>.txt`); for MIT, replace `<year> <copyright holders>` with the policy's copyright line. "Unused licenses": remove that text.
   - `licensing.not-in-policy` or `licensing.kind-mismatch`: give the annotation the license of its kind of content. `odw license policy` prints the table; ask the user when the kind is not clear.
   - A new top-level folder: add an `[[annotations]]` entry with its kind's license, before the `docs/**` entry (the last matching entry wins).
3. `licensing.third-party` entries are content others own: keep their copyright and license as upstream gives them.
4. Keep the README `## License` section in sync with `REUSE.toml`, and rerun until the check passes.
5. Private repositories are proprietary: a `LICENSE` file, no REUSE layout. Never copy private content into a public repository.
