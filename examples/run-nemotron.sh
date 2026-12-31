#!/usr/bin/env bash
# examples/run-nemotron.sh — Run a prompt with NVIDIA Nemotron via Antigravity CLI
set -euo pipefail

MODEL="${MODEL:-custom-nvidia-nemotron-3-5-super-vl-120b-a12b}"
PROMPT="${1:-Hello, what can you do?}"

agy --model "$MODEL" --print-timeout 60s --print "$PROMPT"