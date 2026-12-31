# NVIDIA Free Models + Antigravity CLI

**Production-ready integration of NVIDIA NIM free models with the Antigravity CLI (`agy`).** Two deployment paths: via Antigravity's model catalog, or direct NVIDIA NIM using your own API key (bypasses AGY usage limits).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Antigravity CLI](https://img.shields.io/badge/CLI-antigravity-blue)](https://github.com/google-antigravity/antigravity-cli)
[![NVIDIA NIM](https://img.shields.io/badge/NVIDIA-NIM-green)](https://build.nvidia.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)

---

## Overview

This repository demonstrates how to connect **all free NVIDIA NIM models** to the Antigravity CLI, with a focus on production-grade configuration, documentation, and security.

### Two Ways to Use NVIDIA Free Models

| Path | Command | AGY Limits |
|------|---------|------------|
| **Via Antigravity CLI** | `agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --print "..."` | Subject to AGY plan quota |
| **Direct NVIDIA NIM** | `python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "..."` | **None** — you → NVIDIA directly |

---

## Quick Start

### Option A: Via Antigravity CLI (`agy`)

```bash
# 1. Install Antigravity CLI
brew install antigravity-cli

# 2. Sign in
agy login

# 3. List all NVIDIA models
agy models | grep "NVIDIA NIM"

# 4. Run a prompt
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b \
  --print-timeout 60s \
  --print "Hello, what free NVIDIA models are available?"
```

### Option B: Direct NVIDIA NIM (bypasses AGY limits)

```bash
# 1. Get a free key from https://build.nvidia.com

# 2. Store it in macOS keychain (never committed, never printed)
chmod +x nim/setup-keychain.sh
./nim/setup-keychain.sh "your-nvidia-api-key-here"

# 3. List models
python3 nim/nim.py models

# 4. Chat with any model — no AGY limits
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello!"
```

---

## Repository Structure

```
nvidia-antigravity-models/
├── README.md                      # Project overview + quick start
├── HOWTO_NVIDIA_MODELS.md         # Full how-to: agy path + direct NIM path + model catalog
├── Makefile                       # make test, models, chat, lint, clean, setup-keychain
├── LICENSE                        # MIT
├── CONTRIBUTING.md                # Contribution guidelines
├── .gitignore                     # Python/macOS ignore rules
├── config/
│   └── agy-settings.json          # Example Antigravity settings for NVIDIA models
├── examples/
│   ├── run-nemotron.sh            # Run prompt via `agy`
│   └── run-nim-direct.sh          # Run prompt via direct NIM
└── nim/
    ├── nim.py                     # Python client: calls https://integrate.api.nvidia.com/v1
    ├── setup-keychain.sh          # Store NVIDIA API key in macOS keychain
    └── README.md                  # Direct NIM setup + usage guide
```

---

## Build & Test

```bash
# Syntax-check the Python client
make test

# List all available NVIDIA NIM models
make models

# Chat with a model
make chat MODEL=nvidia/nemotron-3.5-super-vl-120b-a12b PROMPT="Hello!"

# Lint check
make lint

# Clean Python cache
make clean
```

---

## Security

- ✅ API key stored only in macOS keychain — never in a file, never printed
- ✅ `.gitignore` excludes `.env`, `*.pyc`, `__pycache__/`
- ✅ Repository secret scanning enabled
- ✅ Secret scanning push protection enabled
- ✅ No credentials committed anywhere in history

---

## Models Supported

All 30+ free NVIDIA NIM models are accessible, including:

- `nvidia/nemotron-3.5-super-vl-120b-a12b` — Nemotron 3.5 Super VL 120B (VLM)
- `nvidia/nemotron-3-ultra-550b-a55b` — Nemotron 3 Ultra 550B
- `nvidia/nemotron-3.5-lightning-30b-a3b` — Nemotron 3.5 Lightning 30B
- `google/gemma-3-12b-it` — Gemma 3 12B
- `qwen/qwen4-35b-a3b` — Qwen4 35B
- `moonshotai/kimi-k3.1-pro` — Kimi K3.1 Pro
- `bigcode/starcoder2-15b` — StarCoder2 15B

Run `python3 nim/nim.py models` for the complete live list.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built with [Antigravity CLI](https://github.com/google-antigravity/antigravity-cli) and [NVIDIA NIM](https://build.nvidia.com/).*