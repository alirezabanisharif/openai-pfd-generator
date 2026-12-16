# Process Engineering Diagram Generator

Version 1.0.0 · Alireza Banisharif · MIT · Original skill by Scott Duncan

Create **conceptual drawings requiring qualified engineering review**. Never use these files for construction, commissioning, equipment sizing or verification of safety functions.

## Run locally

Unzip into a permanent directory and open a terminal there. Use CPython 3.12. On Windows with the Python launcher, run

    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe engine.py samples/control/diagram.json output
    .venv\Scripts\python.exe prepare_codex.py

On macOS or Linux, run

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python engine.py samples/control/diagram.json output
    .venv/bin/python prepare_codex.py

Open output/diagram.svg or output/diagram.pdf. Choose a new output directory for each CLI job. Existing diagram.* names there will be overwritten. For another design, edit samples/pumping/diagram.json in a copy. JSON is the revision master. An exported diagram.py needs engine.py and its skill directory on PYTHONPATH. Put the script in the plugin root and run it with the same Python environment.

## Install in Codex

The preparation script creates a uniquely named local marketplace next to the extracted folder. Run both commands it prints to register the absolute path and install openai-pfd-generator@engineering-local. Keep the staged directory and virtual environment in place. The script embeds the interpreter and server paths in both staged MCP configurations. Restart Codex or start a fresh task and check the plugin tools. For updates, stage a fresh copy and register that marketplace after removing the old registration. No account upload is required.

Try “Draw a conceptual transfer PFD from a feed tank through P-101 and E-101 to a product tank. Use 100 kg/h throughout as an illustrative assumption. Check total mass flow and export JSON, SVG, PDF and Visio.”

The host model translates language into Diagram arguments using skills/pfd-generator/SKILL.md. The Python engine accepts structured input only. Run server.py for stdio. The portable plugin.json and mcp.json use the Agent Plugins format. .codex-plugin/plugin.json and .mcp.json support Codex. Both target the same engine.

## Choose a drawing

| Kind | Content | Editable starting point |
| --- | --- | --- |
| BFD | Functional blocks, boundaries and recycle paths | samples/recycle |
| PFD | Equipment, process arrows, numbered streams and operating data | samples/pumping, scrubbing, stripping |
| PID | Conceptual P&ID with valve symbols, instrument bubbles and dashed signal lines | samples/control |
| UFD | Utility headers or supply and return paths in utility line style | samples/heat |

Each sample includes a vector SVG, vector PDF, 4000 px PNG, editable-shape VSDX, JSON and Python script. For engineering examples with full material tables, see skills/pfd-generator/examples. Their input is Python. The five original process calculations remain illustrative and case-specific.

## Model and tools

Use schemas/diagram.json for the structural schema. The engine additionally enforces named ports, direction at declared boundaries, fraction sums and unique identifiers. Project fields include title, company, logo_png (base64 PNG without a prefix, up to 1024 px and 180000 encoded characters), client, project, project_number, drawing_number, revision, date, sheet, status, drawn, checked and approved. Leave unknown fields blank. Supply short labels and explicit dates. A4 through A0 are landscape PDF and Visio sizes. SVG uses a 1600 × 1132 viewBox.

Equipment uses tag and symbol. Optional x and y specify the upper left of a 100-unit box. Leave both out for row placement in input order. For catalogue icons mirror horizontally before rotating clockwise by 0, 90, 180 or 270 degrees. Port names follow the geometry. Use boundary feed or product for external sources and sinks. For instruments use FT-101 style tags and dcs for a square surround. Model valves as equipment. Streams connect source and target using tag.port, with optional line, loop, kind, kg_h, bar_abs, temperature_c and mass_fractions. Assign the same loop to related signal edges. Project assumptions, full history, line information and compositions remain in JSON. The sheet prints eight assumptions and two revisions at most. Use short table entries.

| Tool | Purpose |
| --- | --- |
| list_symbols, get_symbol_details | Browse categories and inspect original port names |
| validate_diagram | Route and report warnings, crossings and mass residuals |
| check_mass_balance | Incoming minus outgoing kg/h for each internal unit, excluding signals. Null means missing data or incomplete boundaries. |
| generate_diagram, generate_bfd, generate_pfd, generate_pid, generate_ufd | Generate a sheet. For typed calls, supply matching kind. |
| revise_diagram | Pass an edited full model and a new revision record. Prior records are retained. Enter current signatories and date for the new revision. |
| export_diagram | Supply diagram and formats. SVG and JSON always accompany optional pdf, png, vsdx and py. |

The JSON adapter bounds a sheet to 15 units and 24 connections. Split larger designs into sheets or use the underlying Python library directly. Review warnings and inspect every drawing. A zero residual checks steady-state total mass only. It cannot verify missing streams, component or reaction balances, measurement error, phase behavior or thermodynamics. A signal path alone cannot establish loop correctness. The symbols, instrument conventions and title fields draw on ISO 10628, ISA-5.1 and ISO 7200. House styles, simplified equipment, generic revision fields and conceptual signals have no formal compliance certification.

## Private ChatGPT connection

Run the virtual environment's Python with server.py --http. The default Streamable HTTP endpoint is http://127.0.0.1:8000/mcp. For Docker, build with docker build -t engineering-local . and start with docker run --rm -p 127.0.0.1:8000:8000 engineering-local. The container listens on its internal network. Only attach it to trusted networks. Never expose the unauthenticated listener directly.

1. For a private workspace use an approved [Secure MCP Tunnel or private connection](https://developers.openai.com/apps-sdk/deploy/connect-chatgpt/) to the loopback service. Restrict workspace access and verify that the connector forwards an allowed local Host header. Keep the upstream inaccessible to untrusted clients.
2. For authenticated HTTPS, put an organization-managed OAuth 2.1 MCP gateway in front. Configure protected-resource and authorization-server discovery, PKCE, client registration, token issuer, signature, expiry, resource audience and scope checks using [OpenAI authentication guidance](https://developers.openai.com/apps-sdk/build/auth/). Terminate TLS and enforce authentication, tenant access, request limits and origin checks at the gateway. Forward the MCP protocol headers and rewrite Host for loopback. Keep tokens out of logs. This package supplies no identity provider or gateway.
3. In an eligible ChatGPT workspace, enable developer mode, create a private app using the approved endpoint or tunnel, configure authentication, connect and refresh tools. Test list_symbols and validate_diagram with fictitious data first. Confirm the viewer, downloads and revision workflow before sending confidential data. Local ZIP installation alone cannot connect ChatGPT.
4. The viewer uses ui://engineering/viewer-v1.html and the MCP Apps postMessage handshake. Downloads depend on the host forwarding tool metadata, allowing data URLs and sandbox downloads, and accepting response sizes. Use smaller format requests or local CLI export if restricted. No files are hosted at public URLs.

## Confidentiality

MCP accepts structured data, with no arbitrary path, Python, SVG, command or remote URL arguments. Logo images are decoded locally. Generated Python uses quoted JSON. Treat the upstream low-level Python, CLI paths and example scripts as trusted local code. Stdio writes unique pfd- directories under the user's temporary directory. Remove those directories after collecting files. HTTP jobs and validation use temporary directories cleaned after processing. Both modes return structured project information and file bytes to the requesting host. The host, gateway, OS, logs and backups may retain data under their own policies. Do not send sensitive information through a host without approval. Use the offline CLI when confidentiality requires it.

## Verification and maintenance

Install requirements-test.txt in the environment. Run python test_engine.py, python test_protocol.py and python examples.py. For browser tests install Playwright for Node and local Chrome, then run node test_viewer.cjs. Run the six build scripts under skills/pfd-generator/examples to regenerate the originals. See AUDIT.md for scope and known limitations. From a Git checkout run python package_plugin.py ../openai-pfd-generator.zip after staging all intended files. The workflow tests and uploads a build artifact without publishing a release.

[Codex skills](https://developers.openai.com/codex/skills/) · [OpenAI plugin packaging](https://developers.openai.com/plugins/deploy/submission/) · [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) · [Original repository](https://github.com/alirezabanisharif/claude-pfd-generator)

