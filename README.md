<p align="center"><img src=".github/banner.svg" alt="X AI — The timeline is the signal" width="100%"></p>

<p align="center"><strong>Token discovery. Market context. Trading from the timeline.</strong></p>

# X AI

[GitHub](https://github.com/developerxai1/x-ai) · [Local installation](site/install.html) · [Attribution](UPSTREAM.md)

X AI is an independent browser-extension project that brings token discovery and trading controls to X. Hover a ticker or contract address to open market information, charts, screening signals, and trading controls without leaving the feed.

## Inside the project

| Component | What it contains |
| --- | --- |
| `extension/` | Chrome extension, token scanner, trading panel, wallet bridge and popup |
| `site/` | Product site, install guide and server-side endpoint source |
| `vault-sol/` | Experimental Solana leverage-vault program and tests |
| `vault/` | Experimental EVM leverage-vault contracts and tests |
| `brand/` | X AI brand assets |
| `tools/` | Branding and artwork generators |

## Try the extension locally

1. Download or clone this repository.
2. Open `chrome://extensions` and enable **Developer mode**.
3. Click **Load unpacked** and select `extension/`.
4. Open X and hover a token ticker or contract address.

The extension is plain JavaScript; loading the checked-in folder needs no dependency-install step. This X AI build has no Chrome Web Store listing.

## Project status

Version **0.1.0** is a standalone branded project based on the upstream source. It retains the upstream implementation, including its experimental features and known limitations. The X AI name is branding; an AI model or inference service is not implemented in this version. Live trading functionality has not been validated for this project.

Normal swaps request signing from a connected wallet. Optional one-click trading creates or imports local signing keys, and exchange perps use a local agent key. The custom vaults remain unconfigured. No X AI platform fee or upstream fee recipient is configured.

## Development

- Extension preview: serve `extension/` locally and open `dev/preview.html`.
- Website: serve `site/` locally. Server-side endpoints need their own configured runtime.
- Brand assets: run `python tools/make-brand.py` (Python standard library only).
- Extension ZIPs: `build.sh` produces `dist/x-ai-extension.zip` and `dist/x-ai-store.zip` in a Bash environment with its listed command dependencies available.

## Origin and attribution

Based on [Xeet by XeetDeveloper](https://github.com/XeetDeveloper/xeet), starting at commit `1e2b1406012fcfd5f261de307599320da31608da`. This repository starts with fresh X AI history; source attribution and existing third-party notices are retained. See [UPSTREAM.md](UPSTREAM.md) for source provenance and licensing information.

X AI is independent and is not affiliated with X Corp. or xAI.
