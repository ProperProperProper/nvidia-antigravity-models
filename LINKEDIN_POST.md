# 🚀 Just published: NVIDIA Free Models + Antigravity CLI integration

I've released a public repo that connects **all free NVIDIA NIM models** to the Antigravity CLI (`agy`) — with two deployment paths:

## What it does

1. **Via Antigravity CLI** — Use NVIDIA models already in the AGY catalog (Nemotron, Gemma, Qwen, Kimi, StarCoder, and more)
2. **Direct NVIDIA NIM** — Call NVIDIA NIM with your own API key, bypassing AGY usage limits entirely

## Why it matters

- 🔓 **30+ free NVIDIA models** accessible from one CLI
- ⚡ **Bypass AGY rate limits** with direct NIM API key usage
- 🔐 **Secure by design** — API key in macOS keychain, never committed, secret scanning + push protection enabled
- 📦 **Production-ready** — Makefile, MIT license, contributing guide, example scripts

## Quick start

```bash
# Via Antigravity CLI
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --print-timeout 60s --print "Hello!"

# Or direct NVIDIA NIM (no AGY limits)
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello!"
```

## Repo

🔗 https://github.com/ProperProperProper/nvidia-antigravity-models

#Antigravity #NVIDIA #NIM #AI #CLI #OpenSource #LLM #MachineLearning #DeveloperTools