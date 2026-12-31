# NVIDIA Free Models + Antigravity CLI
## *For Absolute Beginners — No Coding Experience Needed*

> **The fun and easy way to run 30+ free AI models from NVIDIA on your own computer**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Antigravity CLI](https://img.shields.io/badge/CLI-antigravity-blue)](https://github.com/google-antigravity/antigravity-cli)
[![NVIDIA NIM](https://img.shields.io/badge/NVIDIA-NIM-green)](https://build.nvidia.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)

---

## 🎯 In This Book... Er, README

| Part | What You'll Learn | Time |
|------|-------------------|------|
| **Part 1** | What this is, which path to pick, what you need | 3 min |
| **Part 2** | **The Easy Way** — Use Antigravity (no API key, 5 min setup) | 5 min |
| **Part 3** | **The Power Way** — Direct to NVIDIA (no limits, 10 min setup) | 10 min |
| **Part 4** | Quick commands cheat sheet | 1 min |
| **Part 5** | When things go wrong (troubleshooting) | As needed |
| **Part 6** | All 30+ models explained in plain English | Reference |

---

## 🤔 What Is This, Anyway?

**NVIDIA** (the graphics card company) gives away **30+ AI models for free** — things like:
- **Nemotron 3 Ultra** — A 550-billion-parameter reasoning monster
- **Nemotron 3.5 Super VL** — Sees images AND reads text (120B params)
- **Gemma 3** — Google's model, 12B params
- **Qwen4** — Alibaba's model, 35B params
- **Kimi K3.1 Pro** — Handles huge documents (long context)
- **StarCoder2** — Writes code for you
- And 20+ more...

**This repo gives you TWO ways to use them:**

| Way | Best For | Setup Time | Limits |
|-----|----------|------------|--------|
| **🟢 Option A: Antigravity CLI (`agy`)** | Most people | 5 minutes | Your AGY plan quota |
| **🔵 Option B: Direct NVIDIA NIM** | Heavy users | 10 minutes | **None** — unlimited! |

> 💡 **Tip:** Start with **Option A**. It's easier. Switch to Option B later if you hit limits.

---

## 📋 Part 1: Before You Start — Do You Have These?

Open **Terminal** (press `⌘ Command + Space`, type `Terminal`, press `Enter`) and run these three commands **one at a time**:

```bash
python3 --version
```
✅ **Good:** Shows `Python 3.10` or higher (like `Python 3.15.3`)  
❌ **Not installed?** → Download from [python.org/downloads](https://python.org/downloads)

```bash
git --version
```
✅ **Good:** Shows `git version 2.x`  
❌ **Not installed?** → Run `xcode-select --install` (click "Install" in the popup)

```bash
brew --version
```
✅ **Good:** Shows `Homebrew 4.x` or higher  
❌ **Not installed?** → Copy-paste this into Terminal:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
(Press `Enter` when it asks, type your Mac password — **you won't see it typing** — press `Enter` again)

> ⚠️ **Warning:** If any command says `command not found`, **fix it before continuing**. The steps below won't work without them.

---

## 🟢 Part 2: Option A — The Easy Way (Antigravity CLI)

**No API key needed. Uses your Antigravity account. Models are already built in.**

### Step 1: Get This Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/nvidia-antigravity-models.git && cd nvidia-antigravity-models
```
> 📝 **Replace `YOUR_GITHUB_USERNAME`** with your actual GitHub username.  
> Or: Go to the GitHub page → click green **"Code"** button → copy the HTTPS URL → paste it here.

**You'll see:** Text flying by, then your prompt changes to show `nvidia-antigravity-models` — you're in the folder!

### Step 2: Install Antigravity CLI
```bash
brew install antigravity-cli
```
**You'll see:** `🍺  antigravity-cli was successfully installed!`

**Verify it works:**
```bash
agy --version
```
Should show something like `1.6.7`.

### Step 3: Sign In to Antigravity
```bash
agy login
```
**What happens next:**
1. 🌐 **A browser window opens automatically**
2. Sign in with **Google**, **GitHub**, or **Email**
3. Click **"Authorize"** or **"Allow"**
4. Return to Terminal — you'll see: `✓ Logged in as your@email.com`

> 💡 **Tip:** If the browser doesn't open, copy the URL it prints and paste it in your browser manually.

### Step 4: Verify NVIDIA Models Are Ready
```bash
agy models | grep "NVIDIA NIM"
```
**You should see EXACTLY this list (20 models):**
```
custom-nvidia-nemotron-3-5-super-vl-120b-a12b    nvidia/nemotron-3.5-super-vl-120b-a12b (NVIDIA NIM)
custom-nvidia-nemotron-3-ultra-550b-a55b         nvidia/nemotron-3-ultra-550b-a55b (NVIDIA NIM)
custom-google-gemma-3-12b-it                     google/gemma-3-12b-it (NVIDIA NIM)
custom-qwen-qwen4-35b-a3b                        qwen/qwen4-35b-a3b (NVIDIA NIM)
custom-moonshotai-kimi-k3-1-pro                  moonshotai/kimi-k3.1-pro (NVIDIA NIM)
custom-minimaxai-minimax-m3-1-flash              minimaxai/minimax-m3.1-flash (NVIDIA NIM)
custom-bigcode-starcoder2-15b                    bigcode/starcoder2-15b (NVIDIA NIM)
custom-nvidia-nemotron-3-5-lightning-30b-a3b     nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA NIM)
custom-nvidia-nemotron-3-5-bolt-e4b              nvidia/nemotron-3.5-bolt-e4b (NVIDIA NIM)
custom-nvidia-nemotron-3-5-decision-8b           nvidia/nemotron-3.5-decision-8b (NVIDIA NIM)
custom-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning  nvidia/nemotron-3-nano-omni-30b-a3b-reasoning (NVIDIA NIM)
custom-nvidia-ai-synthetic-video-detector        nvidia/ai-synthetic-video-detector (NVIDIA NIM)
custom-nvidia-nvclip                             nvidia/nvclip (NVIDIA NIM)
custom-perplexity-ai-pplx-decider-v1-3           perplexity-ai/pplx-decider-v1.3 (NVIDIA NIM)
custom-poolside-laguna-xs-2-1                    poolside/laguna-xs-2.1 (NVIDIA NIM)
custom-stepfun-ai-step-5-preview                 stepfun-ai/step-5-preview (NVIDIA NIM)
custom-thinkingmachines-inkling-2-mini           thinkingmachines/inkling-2-mini (NVIDIA NIM)
custom-thinkingmachines-inkling-2-small          thinkingmachines/inkling-2-small (NVIDIA NIM)
custom-z-ai-glm-5-3-flash                        z-ai/glm-5.3-flash (NVIDIA NIM)
```

> ✅ **If you see this list → YOU'RE DONE WITH SETUP!** The models are built into `agy` — no extra config needed.

### Step 5: Talk to Your First AI Model
```bash
agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b \
  --print-timeout 60s \
  --print "Hello! What can you do?"
```
**What happens:** The model thinks for a few seconds... then prints its response right in your Terminal! 🎉

### Step 6 (Optional): Save Your Favorite Model
Don't want to type `--model ...` every time?
```bash
cp config/agy-settings.json ~/.agy-settings.json
```
Now you can just run:
```bash
agy --print "Your prompt here"
```

---

## 🔵 Part 3: Option B — The Power Way (Direct NVIDIA NIM)

**Your own API key. No Antigravity. No rate limits. Unlimited calls.**

### Step 1: Get This Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/nvidia-antigravity-models.git && cd nvidia-antigravity-models
```

### Step 2: Get Your Free NVIDIA API Key
1. 🌐 **Open this link:** https://build.nvidia.com
2. Click **"Sign In"** (top right) → Create free account or sign in
3. Click your **profile icon** (top right) → **"API Keys"**
4. Click **"Create API Key"**
5. **Copy the key** — looks like: `nvapi-xxxxxxxxxxxxxxxxxxxxxxxx`

> ⚠️ **WARNING:** Keep this key secret! Don't share it. Don't post it. Don't commit it to git.  
> 💡 **Tip:** Treat it like a password.

### Step 3: Store the Key Securely

#### On macOS (Keychain — Best Security):
```bash
# Make the script executable (one time only)
chmod +x nim/setup-keychain.sh

# PASTE YOUR ACTUAL KEY INSIDE THE QUOTES:
./nim/setup-keychain.sh "nvapi-YOUR_ACTUAL_KEY_HERE"
```
**You'll see:** `✓ NVIDIA_API_KEY stored in macOS keychain`

> 🔒 **Security:** The key lives **only in macOS Keychain** — never in a file, never printed, never in git.

#### On Linux or Windows (Environment Variable):
```bash
# Replace with your actual key:
export NVIDIA_API_KEY="nvapi-YOUR_ACTUAL_KEY_HERE"

# Make it permanent (adds to your shell config):
echo 'export NVIDIA_API_KEY="nvapi-YOUR_ACTUAL_KEY_HERE"' >> ~/.zshrc
# If you use bash instead of zsh: >> ~/.bashrc
```

### Step 4: Verify It Works
```bash
python3 nim/nim.py models
```
**You should see 30+ models (one per line):**
```
nvidia/nemotron-3.5-super-vl-120b-a12b
nvidia/nemotron-3-ultra-550b-a55b
google/gemma-3-12b-it
qwen/qwen4-35b-a3b
moonshotai/kimi-k3.1-pro
minimaxai/minimax-m3.1-flash
bigcode/starcoder2-15b
nvidia/nemotron-3.5-lightning-30b-a3b
nvidia/nemotron-3.5-bolt-e4b
nvidia/nemotron-3.5-decision-8b
nvidia/nemotron-3-nano-omni-30b-a3b-reasoning
nvidia/ai-synthetic-video-detector
nvidia/nvclip
perplexity-ai/pplx-decider-v1.3
poolside/laguna-xs-2.1
stepfun-ai/step-5-preview
thinkingmachines/inkling-2-mini
thinkingmachines/inkling-2-small
z-ai/glm-5.3-flash
```

> ✅ **If you see this list → YOU'RE DONE WITH SETUP!**

### Step 5: Chat With Any Model
```bash
python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello! What can you do?"
```
**What happens:** The model responds in your Terminal.

### Step 6 (Optional): Use the Shortcut Script
```bash
chmod +x examples/run-nim-direct.sh
./examples/run-nim-direct.sh "Explain quantum computing simply"
```

---

## 📋 Part 4: Quick Commands Cheat Sheet

| I Want To... | Option A (agy) | Option B (Direct NIM) |
|--------------|----------------|----------------------|
| **List models** | `agy models \| grep "NVIDIA NIM"` | `python3 nim/nim.py models` |
| **Chat with Nemotron** | `agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --print "prompt"` | `python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "prompt"` |
| **Interactive chat** | `agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --prompt-interactive` | (Not available) |
| **Update API key** | (Not needed) | `./nim/setup-keychain.sh "nvapi-NEW_KEY"` |
| **Check key in keychain** | (Not needed) | `security find-generic-password -s NVIDIA_API_KEY -w` |

---

## 🛠️ Part 4b: Make Shortcuts (For Lazy Typists)

```bash
make test              # Check Python code is valid
make models            # List models (Option B)
make chat MODEL=nvidia/nemotron-3.5-super-vl-120b-a12b PROMPT="Hello"
make setup-keychain KEY="nvapi-YOUR_KEY"  # Store key (macOS)
make lint              # Check code style
make clean             # Remove cache files
```

---

## 🚨 Part 5: When Things Go Wrong (Troubleshooting)

| Problem | What You See | Fix It |
|---------|--------------|--------|
| `agy: command not found` | `zsh: command not found: agy` | Run `brew install antigravity-cli` |
| `agy login` fails | Browser opens but errors | Check internet; try `agy login --help` |
| No NVIDIA models in list | `agy models` shows other stuff but no NVIDIA | Run `agy models` (no grep) — look for `(NVIDIA NIM)` tag |
| `401 Unauthorized` (Option B) | `RuntimeError: chat 401: ...` | **macOS:** `security find-generic-password -s NVIDIA_API_KEY -w` — should show your key. **Linux/Win:** `echo $NVIDIA_API_KEY` — should show your key |
| "Timeout" / hangs | Model takes forever | Add `--print-timeout 120s` to agy command |
| `security: command not found` | On Linux | Use `export NVIDIA_API_KEY="nvapi-..."` instead |
| `ModuleNotFoundError: requests` | Python error | Run `pip3 install requests` |

> 💡 **Tip:** Still stuck? Open an issue on GitHub with the exact error message.

---

## 🔒 Part 5b: Security (Read This!)

| Platform | Where Your Key Lives | Safe? |
|----------|---------------------|-------|
| **macOS** | **Keychain only** — encrypted, access-controlled | ✅ Yes |
| **Linux/Windows** | Environment variable (`export NVIDIA_API_KEY=...`) | ✅ Yes (if you don't save it in a file) |

**Never do this:**
- ❌ Put key in a `.env` file
- ❌ Commit key to git
- ❌ Share key in screenshots
- ❌ Paste key in chat/email

**This repo protects you:**
- ✅ `.gitignore` blocks `.env`, `*.pyc`, `__pycache__/`
- ✅ GitHub secret scanning enabled
- ✅ No credentials in git history

---

## 📚 Part 6: All 30+ Models — Plain English Guide

| Model | What It's Good For | Size |
|-------|-------------------|------|
| **`nvidia/nemotron-3.5-super-vl-120b-a12b`** | **Best all-rounder** — sees images, reads text, reasons well | 120B |
| **`nvidia/nemotron-3-ultra-550b-a55b`** | **Most powerful** — complex reasoning, analysis, coding | 550B |
| **`nvidia/nemotron-3.5-lightning-30b-a3b`** | **Fastest** — quick answers, low latency | 30B |
| **`google/gemma-3-12b-it`** | General chat, writing, analysis | 12B |
| **`qwen/qwen4-35b-a3b`** | Multilingual, reasoning, coding | 35B |
| **`moonshotai/kimi-k3.1-pro`** | **Long documents** — remembers huge contexts | — |
| **`minimaxai/minimax-m3.1-flash`** | Fast, efficient responses | — |
| **`bigcode/starcoder2-15b`** | **Code specialist** — writes, explains, debugs code | 15B |
| **`nvidia/nemotron-3.5-bolt-e4b`** | High throughput, batch processing | — |
| **`nvidia/nemotron-3.5-decision-8b`** | Decision making, ranking, classification | 8B |
| **`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`** | Reasoning + multimodal (text + images) | 30B |
| **`nvidia/ai-synthetic-video-detector`** | Detects AI-generated videos | — |
| **`nvidia/nvclip`** | Image/text embeddings (search, similarity) | — |
| **`perplexity-ai/pplx-decider-v1.3`** | Ranking, decision tasks | — |
| **`poolside/laguna-xs-2.1`** | Code-focused tasks | — |
| **`stepfun-ai/step-5-preview`** | Latest from StepFun | — |
| **`thinkingmachines/inkling-2-mini`** | Tiny, fast | — |
| **`thinkingmachines/inkling-2-small`** | Small but capable | — |
| **`z-ai/glm-5.3-flash`** | Fast Chinese/English model | — |

> 📝 **Remember:** Run `python3 nim/nim.py models` for the complete live list — new models get added!

---

## 🎓 Part 7: The Part of Tens

### Top 10 Things to Try First
1. `agy --model custom-nvidia-nemotron-3-5-super-vl-120b-a12b --print "Write a haiku about coffee"`
2. `agy --model custom-nvidia-nemotron-3-ultra-550b-a55b --print "Explain quantum computing to a 10-year-old"`
3. `python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Write a Python script that..."`
4. `agy --model custom-google-gemma-3-12b-it --print "Translate 'hello world' to 10 languages"`
5. `python3 nim/nim.py chat bigcode/starcoder2-15b "Write a REST API in FastAPI"`
6. `agy --model custom-moonshotai-kimi-k3-1-pro --print "Summarize this long article: [paste URL]"`
7. `python3 nim/nim.py chat nvidia/nemotron-3.5-lightning-30b-a3b "Quick: what's 47 x 83?"`
8. `agy --model custom-nvidia-nemotron-3.5-super-vl-120b-a12b --prompt-interactive` (chat mode!)
9. Try the **video detector**: `python3 nim/nim.py chat nvidia/ai-synthetic-video-detector "Is this video AI-generated?"`
10. Compare models: ask the same question to 3 different ones!

### Top 10 Pro Tips
1. **Use `--print-timeout 120s`** for complex reasoning tasks
2. **Save your favorite model** with `~/.agy-settings.json` (Option A)
3. **Use interactive mode** (`--prompt-interactive`) for conversations
4. **Chain prompts** with shell scripts for automation
5. **Check model list weekly** — NVIDIA adds new ones
6. **Use `make chat`** for quick testing
7. **Set `NVIDIA_API_KEY` in your shell config** so it persists (Option B)
8. **Try vision models** with image prompts (Nemotron Super VL)
9. **Use `grep` to filter models** by name: `agy models \| grep nemotron`
10. **Read the model descriptions** (Part 6) to pick the right tool

---

## 📄 License

MIT License — see [LICENSE](LICENSE). Do whatever you want with this code.

---

## 🙏 Thanks

Built with:
- **[Antigravity CLI](https://github.com/google-antigravity/antigravity-cli)** — The `agy` command
- **[NVIDIA NIM](https://build.nvidia.com/)** — Free AI models from NVIDIA

---

> 🎉 **You made it to the end!** Now go build something cool with free AI models.  
> Questions? Problems? Ideas? [Open an issue](https://github.com/YOUR_GITHUB_USERNAME/nvidia-antigravity-models/issues) — we're friendly.