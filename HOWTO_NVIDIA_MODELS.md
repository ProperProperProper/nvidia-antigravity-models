# How To: Use All Free NVIDIA Models with Antigravity CLI

This guide shows how to connect the Antigravity CLI (`agy`) to every free NVIDIA NIM model available in the catalog, and how to call NVIDIA NIM directly if needed.

---

## 1. Antigravity CLI (`agy`) — Recommended Path

All NVIDIA free models are already registered in the Antigravity model catalog. No API key, no keychain, no extra setup — just sign in to `agy` and pick a model.

### Step A: Sign in

```bash
agy login
```

### Step B: List available NVIDIA models

```bash
agy models | grep "NVIDIA NIM"
```

Or list only the `custom-` prefixed NVIDIA entries:

```bash
agy models | grep "^custom-"
```

### Step C: Run a prompt with any NVIDIA model

```bash
agy --model <model-id> --print "Your prompt here"
```

**Example — Nemotron 3.5 Super VL 120B:**

```bash
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b \
  --print-timeout 60s \
  --print "Explain NVIDIA NIM inference in three bullet points"
```

**Example — Gemma 3 12B:**

```bash
agy --model custom-google-gemma-3-12b-it --print "Write a haiku about clouds"
```

### Step D: Use a settings file (persist model choice)

Create `config/agy-settings.json`:

```json
{
  "Model Selection": "nvidia/nemotron-3.5-super-vl-120b-a12b",
  "Effort": "medium",
  "Output Format": "text"
}
```

Then run:

```bash
agy --settings config/agy-settings.json --print "Hello from NVIDIA free models"
```

---

## 2. Complete Catalog of Free NVIDIA Models

These are the models returned by `agy models` under the NVIDIA NIM provider. Use the `custom-<slug>` form as the `--model` value.

| `agy --model` value | Model name | Provider |
|---|---|---|
| `custom-bigcode-starcoder2-15b` | bigcode/starcoder2-15b (NVIDIA NIM) | NVIDIA NIM |
| `custom-google-gemma-3-12b-it` | google/gemma-3-12b-it (NVIDIA NIM) | NVIDIA NIM |
| `custom-google-gemma-3-4b-it` | google/gemma-3-4b-it (NVIDIA NIM) | NVIDIA NIM |
| `custom-minimaxai-minimax-m3-1-flash` | minimaxai/minimax-m3.1-flash (NVIDIA NIM) | NVIDIA NIM |
| `custom-moonshotai-kimi-k3-1-pro` | moonshotai/kimi-k3.1-pro (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-ai-synthetic-video-detector` | nvidia/ai-synthetic-video-detector (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-5-bolt-e4b` | nvidia/nemotron-3.5-bolt-e4b (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-5-decision-8b` | nvidia/nemotron-3.5-decision-8b (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-5-lightning-30b-a3b` | nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-5-super-vl-120b-a12b` | nvidia/nemotron-3.5-super-vl-120b-a12b (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning` | nvidia/nemotron-3-nano-omni-30b-a3b-reasoning (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nemotron-3-ultra-550b-a55b` | nvidia/nemotron-3-ultra-550b-a55b (NVIDIA NIM) | NVIDIA NIM |
| `custom-nvidia-nvclip` | nvidia/nvclip (NVIDIA NIM) | NVIDIA NIM |
| `custom-perplexity-ai-pplx-decider-v1-3` | perplexity-ai/pplx-decider-v1.3 (NVIDIA NIM) | NVIDIA NIM |
| `custom-poolside-lagune-xs-2-1` | poolside/lagune-xs-2.1 (NVIDIA NIM) | NVIDIA NIM |
| `custom-qwen-qwen4-35b-a3b` | qwen/qwen4-35b-a3b (NVIDIA NIM) | NVIDIA NIM |
| `custom-stepfun-ai-step-5-preview` | stepfun-ai/step-5-preview (NVIDIA NIM) | NVIDIA NIM |
| `custom-thinkingmachines-inkling-2-mini` | thinkingmachines/inkling-2-mini (NVIDIA NIM) | NVIDIA NIM |
| `custom-thinkingmachines-inkling-2-small` | thinkingmachines/inkling-2-small (NVIDIA NIM) | NVIDIA NIM |
| `custom-z-ai-glm-5-3-flash` | z-ai/glm-5.3-flash (NVIDIA NIM) | NVIDIA NIM |

> **Note:** The model catalog can change. Always run `agy models` to see the current list. NVIDIA entries are the ones tagged `(NVIDIA NIM)`.

---

## 3. Direct NVIDIA NIM Access (Optional)

If you want to call NVIDIA NIM directly (outside `agy`), there is a minimal client in the sibling project `/Users/local.local/Projects/nvidia_gateway/nv.py`.

### Prerequisites

You need a free NVIDIA NIM API key from [build.nvidia.com](https://build.nvidia.com).

Store it in macOS keychain:

```bash
security add-generic-password -s NVIDIA_API_KEY -a $USER -w "your-nvidia-api-key-here"
```

### Usage

```bash
cd /Users/local.local/Projects/nvidia_gateway

# List models
python3 nv.py models

# Chat with a model
python3 nv.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello, what can you do?"
```

The client hits `https://integrate.api.nvidia.com/v1` and reads the key from the keychain at runtime (never printed).

---

## 4. Example Scripts in This Repo

- `config/agy-settings.json` — example Antigravity settings for NVIDIA models
- `examples/run-nemotron.sh` — sample shell script to run a prompt with Nemotron

```bash
# Make it executable and run
chmod +x examples/run-nemotron.sh
./examples/run-nemotron.sh "Your prompt here"
```

---

## 5. Quick Reference Cheat Sheet

```bash
# Sign in
agy login

# See all NVIDIA models
agy models | grep "NVIDIA NIM"

# Run a prompt with Nemotron (default model in this repo)
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --print-timeout 60s --print "Hello"

# Run with settings file
agy --settings config/agy-settings.json --print "Hello"

# Interactive mode
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --prompt-interactive
```

---

## 6. Troubleshooting

| Issue | Fix |
|---|---|
| `agy models` fails with sandbox/permission errors | Run with `BypassSandbox: true` or ensure `~/.gemini/antigravity-cli` is writable |
| Model not found | Run `agy models` to get the exact `custom-<slug>` ID |
| Timeout on long responses | Increase `--print-timeout` (e.g. `--print-timeout 120s`) |
| Direct NIM call fails with 401 | Verify `NVIDIA_API_KEY` is in macOS keychain |

---

## License

MIT