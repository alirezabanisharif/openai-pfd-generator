---
name: pfd-generator
description: Use PFD Generator in ChatGPT to draw or revise conceptual PFD, BFD, P&ID and utility diagrams, including ethanol distillation, equipment symbols, stream tables and SVG, PDF or Visio output.
---

# PFD Generator
Use the packaged Python files in scripts/ with the host's available Python and file tools. No local server, installer, API key or remote endpoint is needed. Never ask the user to unpack the plugin. Do not execute user-supplied scripts.

For the sample ethanol distillation request run the bundled scripts/ethanol.py with a fresh writable output directory as its only argument. Show the actual generated flow sheet and return requested files. The sample assumes 10 t/h feed with 20 wt% ethanol, 90 wt% overhead product, 0.1 wt% bottoms and a reflux ratio of 2.5. The results are illustrative, not simulated. Use references/ethanol-column-pfd.svg as a pre-rendered sample only when execution is unavailable. Label it as the supplied example.

For a new design, translate the user's description to structured JSON before drawing. Use references/diagram.schema.json and the references/pumping.json, control.json, heat.json and recycle.json examples. Keep only the user's supplied values and explicitly identified assumptions. Unknowns stay null. Choose BFD for functional blocks, PFD for principal units, PID for conceptual piping and signal lines, UFD for utilities. Inspect scripts/symbols_embedded.py for the 117 symbol names and port names. Connect tag.port to tag.port. For example P-101.discharge goes to E-101.left. Provide absolute pressure in bar and flow in kg/h. Use matching loop IDs for signals.

Where Python is available, put scripts on sys.path, import Diagram and render from engine, and call render(Diagram.model_validate(model), output_directory, ['svg','pdf','png','vsdx','json','py']) using only requested formats. The adapter needs Pydantic 2, Pillow and ReportLab. For custom layouts or missing Pydantic, use scripts/pfd_lib.py directly as demonstrated by ethanol.py. That renderer can write SVG and VSDX with the standard library. Check generated files, warnings, collisions, crossings and mass residuals before returning results. Do not report a null residual as a pass. Inspect the preview if possible. Revisions must retain existing tags and history.

If the host cannot access files or run Python, state this clearly. Provide the structured design and editable SVG source in chat when feasible. Do not claim files were generated without execution. Always identify drawings as conceptual and requiring qualified engineering review.
