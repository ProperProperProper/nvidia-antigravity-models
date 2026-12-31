# NVIDIA Free Models — Direct API Key Usage (Bypasses AGY Limits)

This directory contains a minimal, dependency-light Python client that calls
**NVIDIA NIM directly** at `https://integrate.api.nvidia.com/v1` using **your own
API key**. This bypasses Antigravity CLI (`agy`) usage limits entirely.

## Why use this?

- `agy` routes NVIDIA models through Antigravity's infrastructure, which is subject
  to AGY plan quotas and rate limits.
- With your own NVIDIA NIM API key, you call NVIDIA directly — no AGY limits,
  no middle tier, just you → NVIDIA.

## Prerequisites

1. A free NVIDIA NIM API key from [build.nvidia.com](https://build.nvidia.com).
2. Python 3 with the `requests` library (`python3 -c "import requests"`).

## Setup

### Option A: Store key in macOS keychain (recommended)

```bash
chmod +x nim/setup-keychain.sh
./nim/setup-keychain.sh "your-nvidia-api-key-here"
```

This stores the key under service `NVIDIA_API_KEY`, account `$USER`. The client reads it at runtime and never prints it.

### Option B: Environment variable

```bash
export NVIDIA_API_KEY="your-nvidia-api-key-here"
```

The client checks `NVIDIA_API_KEY` env var first, then falls back to the keychain.

## Usage

```bash
# List all available NVIDIA NIM models
python3 nim/nim.py models

# Chat with Nemotron 3.5 Super VL 120B
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Explain NVIDIA NIM in 3 bullets"

# Chat with a system prompt
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Write a haiku" "You are a poetic coding assistant"

# Stream the response
python3 nim/nim.py chat nvidia/nemotron-3.5-lightning-30b-a3b "Count to 10"  # streaming built into chat()
```

## Example in a shell script

```bash
#!/usr/bin/env bash
export NVIDIA_API_KEY="${NVIDIA_API_KEY:-$(security find-generic-password -s NVIDIA_API_KEY -w)}"
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "$*"
```

## Free NVIDIA Models You Can Call Directly

Run `python3 nim/nim.py models` for the live list. Common free models include:

- `nvidia/nemotron-3.5-super-vl-120b-a12b` — Nemotron 3.5 Super VL 120B (VLM)
- `nvidia/nemotron-3-ultra-550b-a55b` — Nemotron 3 Ultra 550B
- `nvidia/nemotron-3.5-lightning-30b-a3b` — Nemotron 3.5 Lightning 30B
- `nvidia/nemotron-3.5-bolt-e4b` — Nemotron 3.5 Bolt E4B
- `nvidia/nemotron-3.5-decision-8b` — Nemotron 3.5 Decision 8B
- `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` — Nemotron 3 Nano Omni 30B
- `google/gemma-3-12b-it` — Gemma 3 12B
- `google/gemma-3-4b-it` — Gemma 3 4B
- `qwen/qwen4-35b-a3b` — Qwen4 35B
- `moonshotai/kimi-k3.1-pro` — Kimi K3.1 Pro
- `bigcode/starcoder2-15b` — StarCoder2 15B

## How It Works

`nim/nim.py` is a single-file client (~90 lines):

- Resolves the API key from `NVIDIA_API_KEY` env var or macOS keychain.
- `GET /v1/models` — lists available models.
- `POST /v1/chat/completions` — sends a chat request, supports non-streaming and streaming.
- No external SDK required — just `requests`.

## Security

- The API key is **never printed** or logged.
- Keychain storage keeps the key out of shell history and environment dumps.
- Do not commit `setup-keychain.sh` with your key inside it, and never push the key to GitHub.

## Troubleshooting

| Problem | Fix |
|---|---|
| `No NVIDIA API key found` | Run `./nim/setup-keychain.sh <key>` or `export NVIDIA_API_KEY=<key>` |
| `401 Unauthorized` | Verify your key at build.nvidia.com; check for typos |
| `402 / quota` | Free NVIDIA NIM keys have rate limits; wait or upgrade |
| `requests` not installed | `pip install requests` or `pip3 install requests` |

## License

MIT