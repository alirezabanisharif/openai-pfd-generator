# PFD Generator for OpenAI ChatGPT

**Alireza Banisharif** · Independent plugin · ChatGPT edition 1.3.0 · [MIT](LICENSE)

## [Download PFD-Generator-OpenAI.zip](https://github.com/alirezabanisharif/openai-pfd-generator/raw/refs/heads/main/PFD-Generator-OpenAI.zip)

**Already have PFD Generator?** Open [ChatGPT Plugins](https://chatgpt.com/plugins) in the same account and workspace and open **PFD Generator**. Use **Add** only for your first installation.

| What you see | What to do |
| --- | --- |
| First installation | Choose **Add → Add ZIP file** when available, select the unopened ZIP, then choose **Add plugin**. |
| Version 1.3.0 already present | Start a new chat, select **PFD Generator** and try the example below. |
| Older manual installation | Open the existing plugin’s details and choose **Upload new version** if available. Select the current ZIP. |
| A plugin named `openai-pfd-generator` already exists | Cancel **New Plugin**. Find the existing entry in **Plugins** or **Manage** and check its version and owner. Keep its name and settings. |

**If you cannot update**, check the account and workspace. Ask the plugin owner or workspace administrator for help if you lack edit access. For a managed plugin, update it through the original source. ZIP imports do not receive automatic updates. See [OpenAI’s instructions for installing and updating plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

Use either the direct ZIP above or **Code → Download ZIP** from the main branch (`openai-pfd-generator-main.zip`). Both contain the same plugin. Keep the ZIP intact. No Windows installer or custom MCP server is required.

[Illustrated user manual and 117 searchable symbols](docs/PFD-Generator-ChatGPT-Manual.html) · [English video walkthrough](docs/PFD-Generator-ChatGPT-EN.mp4)

Download the manual using **Download raw file** and open the HTML locally to use its interactive atlas.

## Running version 1.3.0

Start a new chat with Python or data analysis available. The default ethanol SVG and PDF example now includes a self-contained Python renderer in the skill text. It works without access to the separate scripts. This compact layout omits utilities and checks mass balances, line intersections and equipment clearance. The full engine and other export formats require access to bundled code. File creation still depends on the chat environment.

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