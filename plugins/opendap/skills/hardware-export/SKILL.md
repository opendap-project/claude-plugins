---
name: hardware-export
description: Generate a component's export/ folder (the component as one unit, for other components and the T1 integration) following the OpenDAP component export contract, and validate it. Use when a component's design reaches a state others must consume, and before a release.
---

# Export a component

The contract, the `export/` contents per domain and the `component.yaml` schema are the [component export contract](https://github.com/opendap-project/tools/blob/main/core/docs/specs/component-export.md); read it first. Consumers read only `export/`; never copy sources there. `<tools>` is the workspace's `public/tools`, or `$ODAP_TOOLS_DIR`.

1. Generate what the component has, one domain at a time, with the commands that produce each file:
   - **Mechanics** (FreeCAD): `freecadcmd <tools>/mechanical/freecad_export.py -- <part>.FCStd export/<component>.step`. It prints the volume and the center of mass for `component.yaml`'s `mechanics`.
   - **Electronics** (KiCad): `kicad-cli pcb export step` (the assembled PCB), `kicad-cli pcb export glb` (renders) and `kicad-cli sch export netlist` (the connector netlist), each with `-o export/<file>`.
   - **Renders** (Blender), **signal paths**, **power and thermal**: only what the component's sources or simulations produced.
2. Write `export/component.yaml`: name, the version (the tag being prepared), the interfaces it implements with their versions, every exported file with its domain, and the mechanics' mass properties. Where the contract lists an open point (units, frames, name formats), show the user the draft and ask before treating that field as final.
3. Validate: `odw component validate --json .` and fix every error; a warning about an unlisted file means list it or remove it.
4. Run `/opendap:licensing-check`, then commit `export/` together with the tag being released.
