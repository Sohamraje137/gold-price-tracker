# Model choice
Benchmarks used: independent tool-calling (BFCL/tau), SWE-bench, Artificial Analysis, measured Mac memory/speed. Maker-only scores discounted.
## 16GB Mac
- Intelligence-first (slow ok): batiai/qwen3.8-27b:iq3, ctx 8192, KV q8
- Fast default: qwen3.5:9b (fits, ~6.8GB, agent context room)
- Instruction-heavy alternative: gemma4:12b (tighter)
- Experimental max quality: Qwen3.8-27B IQ3/Q2 quant, 10-11GB weights, 14GB floor at 4-8k ctx, swaps on 16GB, noticeable quality loss, slow. Try only with small context, apps closed.
  ollama run batiai/qwen3.8-27b:iq3
## 24-32GB
- qwen3.8:27b Q4, glm-4.7-flash
## Cloud/server
- deepseek-v4.1-flash:cloud, glm-5.3-flash:cloud (signals leave device)
