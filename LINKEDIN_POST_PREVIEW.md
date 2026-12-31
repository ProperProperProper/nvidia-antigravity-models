┌──────────────────────────────────────────────────────────────────────────────┐
│  Antigravity · 1h                                                            │
│  🌐 Public · github.com                                                      │
└──────────────────────────────────────────────────────────────────────────────┘

🚀 Just published: NVIDIA Free Models + Antigravity CLI integration

I've released a public repo that connects **all free NVIDIA NIM models** to
the Antigravity CLI (`agy`) — with two deployment paths:

What it does
1. Via Antigravity CLI — Use NVIDIA models already in the AGY catalog
   (Nemotron, Gemma, Qwen, Kimi, StarCoder, and more)
2. Direct NVIDIA NIM — Call NVIDIA NIM with your own API key, bypassing
   AGY usage limits entirely

Why it matters
🔓 30+ free NVIDIA models accessible from one CLI
⚡ Bypass AGY rate limits with direct NIM API key usage
🔐 Secure by design — API key in macOS keychain, never committed,
   secret scanning + push protection enabled
📦 Production-ready — Makefile, MIT license, contributing guide,
   example scripts

Quick start
──────────────────────────────────────────────────────────────────────────────
# Via Antigravity CLI
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b \
  --print-timeout 60s \
  --print "Hello!"

# Or direct NVIDIA NIM (no AGY limits)
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello!"
──────────────────────────────────────────────────────────────────────────────

Repo
🔗 https://github.com/ProperProperProper/nvidia-antigravity-models

┌──────────────────────────────────────────────────────────────────────────────┐
│  github.com/ProperProperProper/nvidia-antigravity-models                     │
│                                                                              │
│  NVIDIA Free Models + Antigravity CLI                                        │
│                                                                              │
│  Private repo for integrating all free NVIDIA NIM models with the            │
│  Antigravity CLI (agy) — two paths: via Antigravity's model catalog, or      │
│  direct NVIDIA NIM using your own API key (bypasses AGY usage limits).       │
│                                                                              │
│  [Code]  [Issues]  [Pull requests]  [Actions]  [Security]  [Insights]       │
│                                                                              │
│  MIT  ·  Antigravity CLI  ·  NVIDIA NIM  ·  Python                           │
└──────────────────────────────────────────────────────────────────────────────┘

#Antigravity #NVIDIA #NIM #AI #CLI #OpenSource #LLM #MachineLearning #DeveloperTools

──────────────────────────────────────────────────────────────────────────────
Preview saved to: LINKEDIN_POST_PREVIEW.md
──────────────────────────────────────────────────────────────────────────────