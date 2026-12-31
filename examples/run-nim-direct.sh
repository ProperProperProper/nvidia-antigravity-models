#!/usr/bin/env bash
# examples/run-nim-direct.sh — Run a prompt with NVIDIA NIM directly (bypasses AGY limits)
set -euo pipefail

MODEL="${MODEL:-nvidia/nemotron-3.5-super-vl-120b-a12b}"
PROMPT="${1:-Hello!}"

python3 nim/nim.py chat "$MODEL" "$PROMPT"