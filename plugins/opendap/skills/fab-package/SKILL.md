---
name: fab-package
description: Build the fab and assembly package (Gerbers with paste only for fitted parts, drill, pick-and-place, turn-key assembly BOM, Interactive HTML BOM, schematic and assembly PDFs, STEP, IPC-2581, stack-up drawing and fab notes, and for a flex its stiffener and bend layers, drawing and table) for a KiCad project, locally. Use before ordering boards or attaching a release.
---

# Build a fab package

Everything runs on the local machine. There is no CI.

1. Find the KiCad project (`*.kicad_pro`) the user means. If there are several, ask.
2. Find the tools: `public/tools` in the OpenDAP workspace, or `$ODAP_TOOLS_DIR`. The fab package script is `electronics/pcb/fab-package.sh`; it runs ERC/DRC through `electronics/hooks/kicad-check.sh` of the same checkout (the engine of the shared `kicad-erc` and `kicad-drc` hooks), which must be at the tag pinned in the repository's `.pre-commit-config.yaml`.
3. Make sure the project uses the right fab rules: a `<project>.kicad_dru` composed by `odw dru` from its `<project>.dru.toml`, with the libs `kicad/design-rules/` set for the target fab and process. If none is present, stop and ask which fab and process.
   If the component pins libs (`component.toml` at its root, `[consumes] libs = "<tag>"`), the project reaches libs through `${ODAP_LIBS_DIR}` and the script sets it to the workspace's libs checkout, which must be at that tag. When the script stops with `workspace.pin_mismatch`, `workspace.pin_unknown` or `workspace.repo_not_found`, report it with the fix command it prints and ask before changing the user's libs checkout; never point `ODAP_LIBS_DIR` at a different release to get past it.
   For a flexible or rigid-flex board (`process = "flex"` or `"rigid-flex"` in `<project>.craft.toml`, [RFC 0023](https://github.com/opendap-project/rfcs/blob/main/text/0023-flex-circuits-in-the-hardware-harness.md)), also check, before running:
   - the rules are a flex set (`design-rules/pcbway-flex/` or the fab's flex set);
   - `odw craft check <project>.kicad_pcb` passes the flex rules CRAFT-200 to CRAFT-212 (craft standard §14): role layers named, stiffeners with their thickness, bend zones named with radius and angle, coverlay settings, fab notes;
   - `coverlay_expansion_mm` is in `<project>.craft.toml`. The prototype fab does not publish it (see "Not published" in libs' `kicad/design-rules/pcbway-flex/README.md`): if it is missing, stop and tell the user the package needs the fab's figure.
4. Run:

   ```sh
   <tools>/electronics/pcb/fab-package.sh <project>.kicad_pro [--variant NAME] [--stackup STACKUP.toml] [--notes FAB-NOTES.toml] [--title TEXT]
   ```

   - `--variant NAME`: the KiCad design variant to build (the population). Without it, the base population. It selects the fab layers, the pick-and-place and the BOM, and the paste layers leave out every part not fitted in it.
   - `--stackup FILE`: the board's stack-up (`odw stackup` format). Adds `<name>-stackup.svg` and `.pdf` (layers, vias, impedance classes; the PDF needs rsvg-convert, otherwise SVG only with a warning).
   - `--notes FILE`: the board's fab notes source (notes with their requirement, questions for the fab; each `confirm` names a question). Without it the fab notes carry only the board's facts.
   - `--title TEXT`: the board's name on the drawing.
   - A board repository may wrap these arguments in its own script (the T1 main board's `pcb/fab.py`); use that wrapper when there is one.

   The script runs ERC and DRC first and stops on errors; for a flex it also runs the flex fab gate and stops on its items. Never pass `--skip-checks` unless the user explicitly asks; a skipped package is marked `UNCHECKED`.
5. Report the package folder (`<project>/fab/<name>-<revision>/`), its `MANIFEST.txt`, the variant built, how many parts are not fitted (from `<name>-fab-notes.md`), the stack-up drawing and the fab notes with their open questions for the fab, and every warning. For a flex, also report the role-layer Gerbers (`<name>-B_Stiffener_PI.gbr`, `<name>-Bend_Lines.gbr` and so on), `<name>-flex-drawing.pdf` and `<name>-flex-table.txt` (layers, stiffener thicknesses, bends), and remind the user that the coverlay is in the solder-mask Gerbers and that the fab's acceptance of this file set is not published. Missing Manufacturer or MPN fields block turn-key assembly; list the affected designators.
6. Never commit `fab/`. Packages are attached to GitHub Releases by the maintainers.
