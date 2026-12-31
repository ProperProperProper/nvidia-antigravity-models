# NVIDIA Free Models + Antigravity CLI

Private repo for integrating **all free NVIDIA NIM models** with the Antigravity CLI (`agy`) — two paths:

1. **Via `agy`** — NVIDIA models already in the Antigravity catalog (subject to AGY plan limits)
2. **Direct NVIDIA NIM** — call NVIDIA NIM with your own API key (bypasses AGY limits entirely)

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

# 4. Run a prompt (use the custom- prefix for NVIDIA models)
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b \
  --print-timeout 60s \
  --print "Hello, what free NVIDIA models are available?"
```

### Option B: Direct NVIDIA NIM (bypasses AGY limits — recommended if you hit AGY quotas)

```bash
# 1. Get a free key from https://build.nvidia.com

# 2. Store it in macOS keychain
chmod +x nim/setup-keychain.sh
./nim/setup-keychain.sh "your-nvidia-api-key-here"

# 3. List models
python3 nim/nim.py models

# 4. Chat with any model — no AGY limits
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello!"
```

---

## Repo Contents

| Path | Purpose |
|---|---|
| `README.md` | This file |
| `HOWTO_NVIDIA_MODELS.md` | Full how-to: `agy` path + direct NIM path + model catalog + cheat sheet |
| `nim/nim.py` | Python client calling `https://integrate.api.nvidia.com/v1` directly |
| `nim/setup-keychain.sh` | Store your NVIDIA API key in macOS keychain |
| `nim/README.md` | Setup + usage for direct API key usage |
| `config/agy-settings.json` | Example Antigravity settings for NVIDIA models |
| `examples/run-nemotron.sh` | Sample shell script to run a prompt via `agy` |
| `examples/run-nim-direct.sh` | Sample shell script to run a prompt via direct NIM |
| `Makefile` | Build/test targets |
| `.gitignore` | Python/macOS ignore rules |
| `LICENSE` | MIT license |
| `CONTRIBUTING.md` | Contribution guidelines |

---

## Build / Test

```bash
# Syntax check the Python client
python3 -m py_compile nim/nim.py && echo "nim.py: OK"

# Or via make
make test

# List available models (requires NVIDIA_API_KEY in keychain or env)
python3 nim/nim.py models
make models

# Test chat (requires NVIDIA_API_KEY)
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Say hello in one sentence"
make chat MODEL=nvidia/nemotron-3.5-super-vl-120b-a12b PROMPT="Say hello in one sentence"
```

---

## License

MIT