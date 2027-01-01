# Can Ollama run a fine-tuned Qwen3.5-2B? Yes (measured 2026-12-31)

This was a tiny technical test on the laptop, **not** the real training. A LoRA learned four
made-up codes (for example `zebra-41`), tested on the same four messages. It says nothing
about how well the model understands shop messages.

- Base: Qwen/Qwen3.5-2B, revision 15852e8c16360a2fea060d615a32b45270f8a8fc, `trust_remote_code=False`
- transformers 5.27.1, peft 0.22.0, torch 2.16.0+cpu, Ollama 0.40.26, llama.cpp master converter

| Stage | Correct codes |
|---|---|
| Base model | 0/4 |
| With LoRA | 4/4 |
| After merge | 4/4 |
| Ollama Q4_K_M (1.29 GB) | 4/4 by chat API, 4/4 by raw prompt, about 27 tokens/s |
| Ollama Q8_0 (2.01 GB) | 4/4 by chat API, 4/4 by raw prompt, about 18 tokens/s |

Speeds come from a few very short answers with 4 threads. Phase 6 will measure them properly.

## Things to remember
- Send `think: false` to Ollama. Without it, our one test put the answer in `thinking` (as bare
  `zebra-41`, not JSON) and left `content` empty.
- Only the language part is trained and exported (1.88B parameters); the vision part is dropped.
- The config lists one MTP layer whose weights are not saved. Conversion and Ollama still worked.
- This used PEFT with a hand-written loop. TRL and the Colab GPU are not tested yet.

Scripts: `scripts/ollama_proof/`
