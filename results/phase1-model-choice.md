# Phase 1: model choice (checked 2026-12-31)

Benchmark scores are published by the Jais 3 team, not measured by us.

| | Jais-3-0.9B | Qwen3.5-2B |
|---|---|---|
| Repository | inception42/Jais-3-0.9B | Qwen/Qwen3.5-2B |
| License | Apache 2.0 | Apache 2.0 |
| Parameters (stored) | 1.08B | 2.27B (includes vision part) |
| Published GGUF, Q4_K_M / Q8_0 | 0.67 / 1.15 GB | 1.28 / 2.01 GB |
| Dialectal Arabic MMLU | 63.7 | 59.5 |
| Dialect identification (QADI) | 65.9 | 24.2 |
| Arabic IFEval | 71.3 | 62.6 |
| Transformers | custom code from the model repo | built in |
| llama.cpp | supported since 2026-10-06 | supported |
| Ollama v0.40.26 bundled engine | architecture included, not run yet | in Ollama library |

Jais revision checked: f60226d182719d74a6262d096f22d0ca277be7dd

Not chosen: LFM3-1.7B (LFM license blocks commercial use at 10M USD yearly revenue or more),
Gemma 4 E2B (3.11 GB at Q4_K_M), Granite 4.2 3B (2.24 GB at Q4_K_M),
Tiny Aya (non-commercial license), MiniCPM5-2B and Aion 2.3B (Arabic not listed).

## Decision (2026-12-31)

The user chose **Qwen/Qwen3.5-2B** as the main model, always loaded with `trust_remote_code=False`.
Condition: prove that Ollama runs a fine-tuned version before the real training.
