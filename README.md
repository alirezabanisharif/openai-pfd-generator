# PFD Generator for OpenAI ChatGPT

**Alireza Banisharif** · Independent plugin · ChatGPT edition 1.2.0 · [MIT](LICENSE)

## [Download PFD-Generator-OpenAI.zip](https://github.com/alirezabanisharif/openai-pfd-generator/raw/refs/heads/main/PFD-Generator-OpenAI.zip)

**Keep the ZIP intact.** Use the link above for ChatGPT. GitHub’s green Code button downloads the full repository instead.

1. Open [ChatGPT on the web](https://chatgpt.com/plugins) and select **Plugins → Add ZIP file**.
2. Select **PFD-Generator-OpenAI.zip** and follow the import prompts.
3. Start a new chat and choose or mention **PFD Generator**.

No extraction, Windows installer or local server is required for this edition. The upload option depends on your account and workspace permissions. New drawings depend on Python and file access in your chat. See [OpenAI’s import instructions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

[Illustrated user manual and 117 searchable symbols](PFD-Generator-ChatGPT-Manual.html) · [English video walkthrough](PFD-Generator-ChatGPT-EN.mp4)

Download the manual using **Download raw file** and open the HTML locally to use its interactive atlas.

## Try ethanol distillation

> Use PFD Generator to draw the bundled ethanol distillation example. Show the condenser, reflux drum, reboiler and eight numbered streams. Check routing and export SVG and PDF.

![Ethanol distillation PFD with eight numbered streams](ethanol-column-pfd.svg)

Follow vapor from C-101 through E-101 to the reflux drum. Stream 5 returns as reflux. Stream 6 leaves as the distillate product. The example uses illustrative assumptions and requires qualified engineering review.

## Developer resources

The ChatGPT ZIP bundles a portable skill and Python drawing code. The optional desktop sources in this repository are maintained separately. The Windows launcher, older desktop archive and MCP server are for the Codex desktop workflow only. They are not required for ChatGPT import.

| File | Purpose |
| --- | --- |
| [symbols_embedded.py](symbols_embedded.py) | 117 vector symbols and named ports |
| [engine.py](engine.py) | Structured diagram validation and rendering |
| [pfd_lib.py](pfd_lib.py) | Drawing, routing and export library |
| [server.py](server.py) | Optional desktop MCP integration |
| [Audit](AUDIT.md) | Desktop regression checks and limitations |
