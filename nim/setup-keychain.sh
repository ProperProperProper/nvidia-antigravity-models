#!/usr/bin/env bash
# setup-keychain.sh — Store your NVIDIA NIM API key in macOS keychain
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <NVIDIA_API_KEY>"
  echo "Get a free key at https://build.nvidia.com"
  exit 1
fi

KEY="$1"

# Delete any existing entry, then add fresh
security delete-generic-password -s NVIDIA_API_KEY -a "$USER" 2>/dev/null || true
security add-generic-password -s NVIDIA_API_KEY -a "$USER" -w "$KEY"

echo "✓ NVIDIA_API_KEY stored in macOS keychain (service: NVIDIA_API_KEY, account: $USER)"
echo ""
echo "Verify:"
echo "  security find-generic-password -s NVIDIA_API_KEY -w"
echo ""
echo "Then run:"
echo "  python3 nim/nim.py models"
echo "  python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b \"Hello\""
