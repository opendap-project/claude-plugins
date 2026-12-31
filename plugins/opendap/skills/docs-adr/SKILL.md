---
name: docs-adr
description: Create, supersede or amend an Architecture Decision Record in an OpenDAP repository's docs/adr/. Use only when the maintainers have taken a decision. Context, ideas, directions and constraints are not ADRs.
---

# Record a decision (ADR)

The front matter and its rules are in the docs gates spec's [ADR front matter](https://github.com/opendap-project/tools/blob/main/documentation/docs/specs/docs-gates.md#adr-front-matter-odw-docs-adr-adr_dir) section (`opendap.adr-front-matter/v1`, checked by `odw docs adr`). What may be an ADR is the contributor guide's "Docs" rule.

1. **Only a decision taken.** Write one only for a decision the maintainers have taken. Context, ideas, open options and constraints go to the requirements file (`/opendap:docs-requirement`), never to an ADR. When unsure, ask.
2. **Where.** `docs/adr/` of the component the decision belongs to, one file per decision, `NNNN-short-title.md`, numbered from `0001` and never renumbered. A new `docs/adr/` is listed in `docs/README.md`.
3. **Write it:**

   ```markdown
   # ADR NNNN: <Title>

   - **Status:** Accepted
   - **Date:** YYYY-MM-DD
   - **Basis:** <requirement IDs, decisions and sources it rests on>

   ## Context

   <The facts the decision rests on, with their sources.>

   ## Decision

   <What was decided, as the maintainers stated it.>

   ## Consequences

   <Only consequences the maintainers confirmed; omit the section otherwise.>
   ```

4. **Changing a decision.** Never rewrite an accepted ADR's text. A new ADR that replaces it whole names it in `Supersedes`, and the old one's `Status` becomes `Superseded by [ADR NNNN](file)`; one that changes it in part uses `Amends` and `Amended by`. Facts learned later go in the old one's `Notes`, dated.
5. **Check.** Run `odw docs adr docs/adr` and `odw docs check docs/adr` and fix what they report.
6. Facts, not the work behind them: never link research notes or plans, and never record prices, stock, quotes or suppliers' terms.
