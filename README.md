# NVIDIA Free Models + Antigravity CLI

Private repo for integrating NVIDIA free models (via NVIDIA NIM) with the Antigravity CLI (`agy`).

## Overview

This repo contains example configurations and usage patterns for running NVIDIA free models through the Antigravity CLI.

## Quick Start

1. Install Antigravity CLI:

```bash
brew install antigravity-cli
```

2. Sign in:

```bash
agy login
```

3. List available NVIDIA models:

```bash
agy models
```

4. Run a prompt using an NVIDIA free model:

```bash
agy --model nvidia/nemotron-3.5-super-vl-120b-a12b --print "Hello, what free NVIDIA models are available?"
```

## Example: NVIDIA Nemotron Super VL

```bash
agy --model nvidia/nemotron-3.5-super-vl-120b-a12b \
  --print-timeout 60 \
  --print "Explain how NVIDIA NIM inference works in 3 bullet points."
```

## Repo Contents

- `README.md` — this file
- `HOWTO_NVIDIA_MODELS.md` — how to connect all free NVIDIA models to the Antigravity CLI (via `agy`)
- `nim/` — direct NVIDIA NIM client using your own API key (bypasses AGY limits)
  - `nim/nim.py` — Python client calling `https://integrate.api.nvidia.com/v1`
  - `nim/setup-keychain.sh` — store your NVIDIA API key in macOS keychain
  - `nim/README.md` — setup and usage for direct API key usage
- `config/` — example Antigravity settings for NVIDIA models
- `examples/` — sample prompts and scripts

## License

MIT