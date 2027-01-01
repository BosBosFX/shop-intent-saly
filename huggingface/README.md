---
license: apache-2.0
base_model: Qwen/Qwen3.5-2B
base_model_relation: finetune
language:
- ar
- en
pipeline_tag: text-generation
library_name: gguf
tags:
- intent-classification
- arabic
- e-commerce
- lora
- synthetic-data
---

# shop-intent-saly

Reads one online shop message in Arabic (Gulf, Egyptian, standard), English or a mix, and returns one action as JSON:

```
"وين طلبي؟"  →  {"action": "track"}
```

Actions: `order`, `cancel`, `track`, `ask_human`, `other`. It is a LoRA fine-tune of [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B), merged and converted to GGUF. Text only: the vision part of Qwen3.5 was removed.

**Trained and tested only on synthetic messages.** An AI assistant wrote the patterns. No customer data was used, and results on real customers are unknown.

Code, data, training notebook and Spring Boot API: [github.com/BosBosFX/shop-intent-saly](https://github.com/BosBosFX/shop-intent-saly)

## Use it with Ollama

Download `shop-intent-saly-Q5_K_M.gguf` and `Modelfile` into one folder. The Modelfile already contains the required prompt.

```bash
ollama create shop-intent-saly -f Modelfile
curl http://localhost:11434/api/chat -d '{
  "model": "shop-intent-saly", "stream": false, "think": false,
  "messages": [{"role": "user", "content": "عايز ألغي الأوردر"}]
}'
```

- **Send `"think": false`.** Without it, the answer may be missing from `content`.
- Keep temperature at 0, and send one message per request, without chat history.
- In other programs, use the system prompt from the Modelfile unchanged. The scores below are valid only with it.

## Results

400 synthetic test messages, 80 per action, measured with Ollama 0.40.26 on an Intel i7-11370H CPU.

| | Qwen3.5-2B, same prompt (Q8) | This model (Q5) |
|---|---|---|
| **Accuracy** | 74.5% | **82.0%** (95% range 77.9–85.5%) |
| Macro F1 | 74.8% | 82.0% |
| Valid JSON | 100% | 100% |

At the same Q8 level, this model scored 82.3%.

| F1 | order | cancel | track | ask_human | other |
|---|---|---|---|---|---|
| Before | 80.8 | 72.9 | 82.6 | 73.4 | 64.3 |
| After | 88.2 | 78.2 | 83.1 | 80.7 | 79.8 |

| Accuracy | English | Standard Arabic | Gulf | Egyptian | Mixed |
|---|---|---|---|---|---|
| Before | 87.5% | 80.0% | 70.0% | 68.8% | 66.2% |
| After | 92.5% | 90.0% | 81.2% | 80.0% | 66.2% |

Q5_K_M uses 1.68 GB of memory and takes about 0.6 seconds per message on that CPU, after the first one.

## Limits

- **About 1 in 5 test messages is wrong.** Ask the customer to confirm before you cancel or change anything.
- "Where is it? If it is late, cancel it" should be `track`, but the model usually says `cancel` (1 of 5 correct; 5 of 5 before training).
- Arabic in Latin letters (`wain talabi`) is weak: 14 of 28 correct.
- It knows only five actions and one shop's rules. Refunds, returns and order changes are all `ask_human`.
- Only Gulf, Egyptian and standard Arabic were tested. It is not a general chat model.
- One person checked 100 of the 400 test labels by hand.

## Training

1,400 synthetic messages, LoRA rank 16 and alpha 32 on all linear layers, learning rate 2e-4, 16 messages per update, TRL 1.21.0 and PEFT 0.22.0 on a Colab T4 in 16-bit. The best checkpoint, chosen on 200 validation messages, was after one pass over the data. Base revision: `15852e8c16360a2fea060d615a32b45270f8a8fc`.

## License

Apache 2.0, like the base model. Changes from Qwen3.5-2B: language weights fine-tuned for this task, vision part removed, converted to GGUF and quantized.
