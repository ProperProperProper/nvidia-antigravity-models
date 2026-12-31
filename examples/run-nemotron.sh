#!/usr/bin/env bash
# Example: run a prompt with NVIDIA Nemotron Super VL via Antigravity CLI
set -euo pipefail

MODEL="${MODEL:-nvidia/nemotron-3.5-super-vl-120b-a12b}"
PROMPT="${1:-Hello, what can you do?}"

agy --model "$MODEL" --print-timeout 60 --print "$PROMPT"