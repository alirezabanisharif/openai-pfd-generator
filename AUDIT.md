# Version 1.1.0

The embedded symbol set and offline manual extend the original package. The following notes describe the earlier conversion and initial test scope. See README.md for current installation instructions.

# Conversion and verification record

Source is the supplied claude-pfd-generator-main.zip, Claude plugin version 1.3.1. The source archive contained no Git history. Main in the accompanying bundle is an imported snapshot. The conversion is on openai-plugin. LICENSE retains the original MIT notices. UPSTREAM.md, CONTRIBUTING.md and references/upstream-skill.md are historical context. Use the root README for this edition.

## Reuse decisions

- pfd_lib.py remains the drawing and export engine. Retained obstacle registration, A* routing with bend penalties, margin retries and fallback, stream flags, text occupancy checks, crossings, stream table, notes and revision furniture. Added port-preserving quarter turns and coordinate mapping for group transforms in the built-in PNG, PDF and VSDX paths. Removed fictional default branding. The adapter pins nozzles, adds clearance stubs and exempts each terminal segment only at its own equipment box. Inspect routes through crowded sheets manually. A fallback elbow can still collide.
- pid_lib.py remains a trusted stand-alone legacy API. The new structured PID adapter uses the shared PFD router and instrument primitive for consistent file export. It does not import arbitrary P&ID SVG files or implement ISA loop design rules.
- build_symbols.py and the eight-category catalogue remain unchanged. Parsed supplied SVG and JSON and regenerated all 117 individual SVGs in scratch space. All matched after text newline normalization. The adapter adds block and instrument primitives. Existing ISA, layout, style and symbol reference documents remain under the skill.
- The original optional renderer requirements are preserved in scripts. Root dependencies use Pillow and ReportLab to avoid native Cairo requirements. Native SVG is the master for visual fidelity. Built-in exports simplify gradients, clipping and curves. Visio omits raster logos and creates individual editable shape geometry and text, without intelligent glued connections or grouped equipment masters.
- Replaced Claude manifests and the release workflow. The portable manifests were checked with the bundled Agent Plugins 1.0.0 schemas from https://agent-plugins.org/schemas/1.0.0/ and the Codex package was staged and installed in an isolated CLI profile. Natural-language interpretation belongs to the host skill. No API key, external AI renderer or publication step is included.

## Local results on Windows and CPython 3.12

| Check | Result |
| --- | --- |
| HDA, ethanol, MEA CO2 capture, TEG, methanol and symbol sheet | All six scripts completed and exported. Zero library QA issues. Methanol reports one crossing between lines 13 and 17. Methanol and TEG have routes with at least three bends. |
| Six new structured cases | Rendered, no reported collisions or crossings. Simplified connectivity demonstrations only. |
| Geometry and data | Rotated and mirrored port checks and off-origin primitive bounds for 117 icons. Visio page XML parsed for each. Negative tests included invalid ports, path-like tags, mass fractions, negative flows, collisions and crossings. |
| Exports | PDF and VSDX page dimensions verified for A4 to A0. Sample PDFs contain selectable text and no raster page images. Sample Visio packages contain multiple text and geometry shapes and no media payload. PNG width checked. Generated Python reproduced the SVG in the round-trip test. |
| Protocol | SDK client initialized, loaded viewer resource and invoked all 11 tools over stdio and localhost Streamable HTTP. Validated output schemas, revision changes, actual file bytes and bad-input errors. |
| Viewer | Local Chrome with a simulated parent passed handshake, image loading, zoom, drag, fit, selection, catalogue, revise and export requests, and SVG download. Rendered drawing previews were visually reviewed at reduced scale. |

## Outstanding verification

No production gateway, OAuth tenant, live ChatGPT app, interactive Codex conversation, native Visio editing session, Docker daemon or hosted Actions runner was tested. Verify these in the target environment before rollout. The documentation describes the remaining deployment steps. Neither visual review nor programmatic checks establish engineering validity. Original examples and catalogue assets are retained as reference material. The supplied historical C-201 example is a static asset with no corresponding build script.

