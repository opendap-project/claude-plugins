---
name: fab-package
description: Build the fab and assembly package (Gerbers, drill, pick-and-place, turn-key assembly BOM, Interactive HTML BOM, schematic and assembly PDFs, STEP, IPC-2581) for a KiCad project, locally. Use before ordering boards or attaching a release.
---

# Build a fab package

Everything runs on the local machine. There is no CI.

1. Find the KiCad project (`*.kicad_pro`) the user means. If there are several, ask.
2. Find the tools: `public/tools` in the OpenDAP workspace, or `$ODAP_TOOLS_DIR`. The fab package script is `electronics/pcb/fab-package.sh`; it runs ERC/DRC through `electronics/hooks/kicad-check.sh` of the same checkout (the engine of the shared `kicad-erc` and `kicad-drc` hooks), which must be at the tag pinned in the repository's `.pre-commit-config.yaml`.
3. Make sure the project uses the right fab rules: a `<project>.kicad_dru` copied from `kicad-lib/design-rules/` for the target fab and process. If none is present, stop and ask which fab and process.
4. Run:

   ```sh
   <tools>/electronics/pcb/fab-package.sh <project>.kicad_pro
   ```

   The script runs ERC and DRC first and stops on errors. Never pass `--skip-checks` unless the user explicitly asks; a skipped package is marked `UNCHECKED`.
5. Report the package folder (`<project>/fab/<name>-<revision>/`), its `MANIFEST.txt`, and every warning. Missing Manufacturer or MPN fields block turn-key assembly; list the affected designators.
6. Never commit `fab/`. Packages are attached to GitHub Releases by the maintainers.
