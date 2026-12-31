# Build & Test Targets

.PHONY: help test models chat lint clean

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

test:  ## Syntax-check the Python client
	python3 -m py_compile nim/nim.py && echo "nim.py: OK"

models:  ## List all available NVIDIA NIM models
	python3 nim/nim.py models

chat:  ## Chat with a model (usage: make chat MODEL=... PROMPT=...)
	python3 nim/nim.py chat $(MODEL) "$(PROMPT)"

lint:  ## Basic lint check
	@python3 -m py_compile nim/nim.py >/dev/null 2>&1 && echo "nim.py: syntax OK" || echo "nim.py: syntax FAIL"

clean:  ## Remove Python cache files
	rm -rf nim/__pycache__ *.pyc .pytest_cache

setup-keychain:  ## Store NVIDIA API key in macOS keychain (usage: make setup-keychain KEY=...)
	./nim/setup-keychain.sh "$(KEY)"