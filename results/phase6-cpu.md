# Phase 6: model sizes on the laptop CPU (measured 2027-01-01)

Laptop: Intel i7-11370H (4 cores), 16 GB RAM, no GPU. Linux, plugged in. Ollama 0.40.26, 4 threads, one model at a time.
Prompt: `c_rules_examples.txt`. Accuracy uses the 200 validation messages, because this step makes a choice.

| Version | File | Memory (peak) | Median per message | First message | Tokens/s | Accuracy | Same answers as Q8 |
|---|---|---|---|---|---|---|---|
| Q8_0 | 2.01 GB | 2.27 GB | 0.73 s | 8.5 s | 20.0 | 87.0% | 200 of 200 |
| Q5_K_M | 1.42 GB | 1.68 GB | 0.61 s | 4.7 s | 25.3 | 86.5% | 195 of 200 |
| Q4_K_M | 1.29 GB | 1.55 GB | 0.52 s | 5.6 s | 28.5 | 86.0% | 191 of 200 |

- Valid JSON: 100% for all three.
- Speed: one run of 29 messages per version, short answers. "First message" was measured once and includes loading the model
  and reading the long prompt; the disk cache can change it. Later messages reuse the prompt.
- Accuracy gaps are 1 or 2 messages of 200, too small to say which version is more accurate.
- Q4_K_M answered `cancel` for 2 `track` messages (same pattern) that Q8_0 got right. Q5_K_M made no new mistake of this kind.
- Scripts: `merge_lora.py`, `measure_cpu.py`, `evaluate.py`. Q5 and Q4 were made with llama-quantize from a BF16 GGUF.
