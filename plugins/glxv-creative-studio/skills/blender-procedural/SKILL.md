---
name: blender-procedural
description: "Create, adapt, render or inspect 3D scenes in Blender using Python and the CLI. Use for procedural modeling, Geometry Nodes, materials, cameras, rigging, simulation, animation or GLB/glTF mesh delivery. Use video tools to re-encode a finished video."
---

# Procedural Blender

First identify what the deliverable needs to do. A render may rely on lights and compositing that a game importer will never see. For a model, also define units, origin, orientation, triangle budget and target capabilities where relevant.

Use the available Blender installation with its bundled `bpy`. For local automation, prefer a background process isolated from the open project. Inspect scripts and asset provenance before execution. Work on a copy when editing existing files. The examples below start with an empty scene.

- To generate a miniature, direct the camera, work with lighting, materials and instances or troubleshoot a render, see [Scene setup and rendering](references/cena.md). [moongarden.py](scripts/moongarden.py) is a parameterized example that produces a preview, an editable scene and a GLB.
- For rigging, curves, constraints and simulation, consult [Motion and caching](references/movimento.md) only as needed.
- For interchange and checks in a separate process, see [Export and reimport](references/intercambio.md). [check_glb.py](scripts/check_glb.py) tests meshes in a self-contained GLB.

For “generate a garden and deliver the GLB,” inspect a preview, refine the scene and reimport the export. For “find out why the character slides,” compare evaluated contact points in world space during contact frames. Avoid rebuilding the project to answer a narrow question.

Deliver the requested output with the version, parameters needed to reproduce it, evidence and limitations. Distinguish rendering in Blender, reopening the project, reimporting geometry and testing in the target application.
