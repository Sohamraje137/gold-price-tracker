#!/bin/sh
set -eu
# 16GB Mac defaults. Free, local, unlimited use.
ollama pull glm-ocr
ollama pull qwen3-vl:8b
echo "TinyASR: git clone https://github.com/dkaraush/tinyasr && cd tinyasr && cargo build --release --features c-api"
echo "PDF tools: brew install poppler tesseract"
