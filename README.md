# PFD Generator for OpenAI ChatGPT

**Alireza Banisharif** · Independent plugin · ChatGPT edition 1.3.0 · [MIT](LICENSE)

## [Download PFD-Generator-OpenAI.zip](https://github.com/alirezabanisharif/openai-pfd-generator/raw/refs/heads/main/PFD-Generator-OpenAI.zip)

**Keep the ZIP intact.** Use the direct link above or select **Code → Download ZIP** on the main branch for `openai-pfd-generator-main.zip`. Download a fresh copy if you have an older archive. The plugin files are now included directly in the repository.

1. Open [ChatGPT on the web](https://chatgpt.com/plugins) and select **Plugins → Add ZIP file**.
2. Select the ZIP you downloaded and follow the import prompts.
3. Start a new chat and choose or mention **PFD Generator**.

No extraction, Windows installer or local server is required for this edition. The upload option depends on your account and workspace permissions. New drawings depend on Python and file access in your chat. See [OpenAI’s import instructions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

[Illustrated user manual and 117 searchable symbols](docs/PFD-Generator-ChatGPT-Manual.html) · [English video walkthrough](docs/PFD-Generator-ChatGPT-EN.mp4)

Download the manual using **Download raw file** and open the HTML locally to use its interactive atlas.

## Running version 1.3.0

If you imported an earlier copy, download the updated ZIP and import it again. Start a new chat with Python or data analysis available. The default ethanol SVG and PDF example now includes a self-contained Python renderer in the skill text. It works without access to the separate scripts. This compact layout omits utilities and checks mass balances, line intersections and equipment clearance. The full engine and other export formats require access to bundled code. File creation still depends on the chat environment.

## Try ethanol distillation

> Use PFD Generator to draw the bundled ethanol distillation example. Show the condenser, reflux drum, reboiler and eight numbered streams. Check routing and export SVG and PDF.

![Ethanol distillation PFD with eight numbered streams](examples/ethanol-column-pfd.svg)

Follow vapor from C-101 through E-101 to the reflux drum. Stream 5 returns as reflux. Stream 6 leaves as the distillate product. The example uses illustrative assumptions and requires qualified engineering review.

## Repository guide

| Folder | Contents |
| --- | --- |
| [docs](docs/) | Illustrated manual, English video and change log |
| [examples](examples/) | Ethanol distillation, flow control and transfer line diagrams |
| [desktop](desktop/) | Optional Codex desktop installer, Python sources and MCP server |
| [archive](archive/) | Historical Git bundle |

For the complete development tree, clone the repository. The source archive is configured to omit desktop, media, backup files and nested ZIPs. For desktop development, see the [drawing engine](desktop/engine.py), [symbol library](desktop/symbols_embedded.py) and [audit notes](docs/AUDIT.md). Keep the Windows launcher and the desktop ZIP together in the same folder.