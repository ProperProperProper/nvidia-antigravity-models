#!/usr/bin/env python3
"""
NVIDIA NIM direct client — uses your own API key, bypasses Antigravity CLI limits.

Reads the NVIDIA API key from macOS keychain (service: NVIDIA_API_KEY) at runtime.
Calls https://integrate.api.nvidia.com/v1 directly.

Setup:
    # 1. Get a free key from https://build.nvidia.com
    # 2. Store it in macOS keychain:
    security add-generic-password -s NVIDIA_API_KEY -a $USER -w "your-api-key"

    # 3. List models
    python3 nim/nim.py models

    # 4. Chat with a model
    python3 nim/nim.py chat nvidia/nemotron-3.5-super-vl-120b-a12b "Hello, what can you do?"

Environment override:
    NVIDIA_API_KEY   — set this env var instead of using the keychain
"""

import json
import os
import subprocess
import sys

import requests

BASE = "https://integrate.api.nvidia.com/v1"


def api_key() -> str:
    """Resolve NVIDIA API key from env var first, then macOS keychain."""
    env_key = os.environ.get("NVIDIA_API_KEY", "").strip()
    if env_key:
        return env_key
    try:
        return subprocess.check_output(
            ["security", "find-generic-password", "-s", "NVIDIA_API_KEY", "-w"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def headers() -> dict:
    key = api_key()
    if not key:
        raise RuntimeError(
            "No NVIDIA API key found. Set NVIDIA_API_KEY env var or store it in "
            "macOS keychain: security add-generic-password -s NVIDIA_API_KEY -a $USER -w '<key>'"
        )
    return {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def list_models() -> list[str]:
    r = requests.get(BASE + "/models", headers=headers(), timeout=30)
    if r.status_code != 200:
        raise RuntimeError(f"models {r.status_code}: {r.text[:300]}")
    return [m["id"] for m in r.json()["data"]]


def chat(model: str, prompt: str, system: str | None = None,
         max_tokens: int = 2048, temperature: float = 0.2, stream: bool = False) -> str:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    payload = dict(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
        stream=stream,
    )
    r = requests.post(BASE + "/chat/completions", headers=headers(),
                      json=payload, timeout=180, stream=stream)

    if r.status_code != 200:
        raise RuntimeError(f"chat {r.status_code}: {r.text[:300]}")

    if stream:
        out = []
        for line in r.iter_lines():
            if line:
                text = line.decode("utf-8", errors="replace")
                if text.startswith("data: "):
                    data = text[6:]
                    if data.strip() == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                        delta = chunk["choices"][0]["delta"].get("content", "")
                        if delta:
                            out.append(delta)
                    except (json.JSONDecodeError, KeyError, IndexError):
                        pass
        return "".join(out)

    return r.json()["choices"][0]["message"]["content"]


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "models":
        for m in list_models():
            print(m)
    elif cmd == "chat":
        if len(sys.argv) < 4:
            print("usage: python3 nim/nim.py chat <model> <prompt> [system]")
            sys.exit(1)
        model = sys.argv[2]
        prompt = sys.argv[3]
        system = sys.argv[4] if len(sys.argv) > 4 else None
        print(chat(model, prompt, system=system))
    else:
        print(f"unknown command: {cmd}")
        sys.exit(1)


if __name__ == "__main__":
    main()
