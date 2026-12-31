# Contributing

## How to add a new NVIDIA model

1. Run `agy models | grep "NVIDIA NIM"` to confirm the model is in the Antigravity catalog.
2. Add it to the model table in `HOWTO_NVIDIA_MODELS.md`.
3. For direct NIM access, test it with `python3 nim/nim.py chat <model-id> "Hello"`.
4. Update `nim/README.md` if you want it listed as a common free model.

## Pull requests

- Never commit your actual NVIDIA API key.
- `.gitignore` excludes `.env`, `__pycache__`, `*.pyc`, `.DS_Store`.
- Test syntax with `python3 -m py_compile nim/nim.py` before pushing.

## Code of conduct

Be respectful. This is a personal integration repo — no enterprise support.