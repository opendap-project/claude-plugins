---
name: electronics-fab-package
description: Build the fab and assembly package (Gerbers with paste only for fitted parts, drill, pick-and-place, assembly BOM, Interactive HTML BOM, schematic and assembly PDFs, STEP, IPC-2581, stack-up drawing and fab notes, and for a flex its stiffener and bend layers, drawing and table) for a KiCad project, locally, with odw pcb fab. Use before ordering boards or attaching a release.
---

# Build a fab package

The tool is `odw pcb fab` (`odw pcb fab --help` is its full usage; the [electronics README](https://github.com/opendap-project/tools/blob/main/electronics/README.md) describes the package). Everything runs on the local machine.

1. Find the KiCad project (`*.kicad_pro`) the user means; if there are several, ask. If the board's repository wraps the tool with its own arguments (the T1 main board's `pcb/fab.py`), use that wrapper.
2. Check the inputs the package depends on:
   - The rules: a `<project>.kicad_dru` composed by `odw dru` from its `<project>.dru.toml`, with libs `kicad/design-rules/` for the target fab and process. If there is none, stop and ask which fab and process.
   - A flexible or rigid-flex board (`process = "flex"` or `"rigid-flex"` in `<project>.craft.toml`, [RFC 0023](https://github.com/opendap-project/rfcs/blob/main/text/0023-flex-circuits-in-the-hardware-harness.md)): a flex rule set, `odw craft check <project>.kicad_pcb` clean on the flex rules, and `coverlay_expansion_mm` in `<project>.craft.toml`. If that figure is missing, stop: the package needs the fab's value.
3. Run `odw pcb fab <project>.kicad_pro --check` first (ERC, DRC and, for a flex, the flex fab gate; it writes nothing), then `odw pcb fab <project>.kicad_pro [--variant NAME] [--stackup STACKUP.toml] [--notes FAB-NOTES.toml] [--title TEXT]`.
   - When it stops with `workspace.pin_mismatch`, `workspace.pin_unknown` or `workspace.repo_not_found` (the libs release the component pins), report it with the fix it prints and ask before changing the user's libs checkout; never point `ODAP_LIBS_DIR` at another release to get past it.
   - Never pass `--skip-checks` unless the user explicitly asks; such a package is marked `UNCHECKED`.
4. Report the package folder (`<project>/fab/<name>-<revision>/`), its `MANIFEST.txt`, the variant built, the parts not fitted (from `<name>-fab-notes.md`), the stack-up drawing, the fab notes' open questions for the fab, and every warning. For a flex, also the role-layer Gerbers, `<name>-flex-drawing.pdf` and `<name>-flex-table.txt`, and that the coverlay is in the solder-mask Gerbers. Missing Manufacturer or MPN fields block turn-key assembly: list the designators.
5. Never commit `fab/`; the shared `no-fab-outputs` hook rejects it. Packages are attached to GitHub Releases by the maintainers.
