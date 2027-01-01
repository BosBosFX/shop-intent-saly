# shop-intent-saly

A small language model that reads an online shop message in Arabic (Gulf, Egyptian, standard), English or a mix, and returns **one action as JSON**. It runs on a laptop CPU, without a GPU.

```
"وين طلبي؟"  →  {"action": "track"}
```

| Action | The customer… |
|---|---|
| `order` | wants to buy something now, or confirms a purchase |
| `cancel` | wants to stop an order they already made |
| `track` | asks where an order is or when it arrives |
| `ask_human` | wants a person, a refund, a return or a change, or reports a problem |
| `other` | says anything else: greetings, prices, stock, general questions |

It is [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) fine-tuned with LoRA. The repository has the data, training notebook, evaluation scripts and a Spring Boot API.

> **All data is synthetic.** An AI assistant wrote the message patterns and a script filled them in. No customer data was used. The scores below may not hold for real customers.

## Results

400 synthetic test messages, 80 per action. Same prompt and scoring for both models, on an Intel i7-11370H laptop CPU.

| | Before training (Q8) | After training (Q5) |
|---|---|---|
| **Accuracy** | 74.5% | **82.0%** |
| Likely range (95%) | 70.0–78.5% | 77.9–85.5% |
| Macro F1 | 74.8% | 82.0% |
| Valid JSON | 100% | 100% |

The two models use different compression. At the same Q8 level, the trained model scored 82.3%.

| Action | F1 before | F1 after | | Language | Accuracy before | Accuracy after |
|---|---|---|---|---|---|---|
| `order` | 80.8 | 88.2 | | English | 87.5% | 92.5% |
| `cancel` | 72.9 | 78.2 | | Standard Arabic | 80.0% | 90.0% |
| `track` | 82.6 | 83.1 | | Gulf | 70.0% | 81.2% |
| `ask_human` | 73.4 | 80.7 | | Egyptian | 68.8% | 80.0% |
| `other` | 64.3 | 79.8 | | Mixed | 66.2% | 66.2% |

Training fixed 60 messages and broke 30 that were right before. Every mistake is listed in [the full report](results/phase7-final-test-q5.md).

### Size and speed on the CPU

| Version | File | Peak memory | Median per message | Validation accuracy |
|---|---|---|---|---|
| Q8_0 | 2.01 GB | 2.27 GB | 0.73 s | 87.0% |
| **Q5_K_M (used)** | 1.42 GB | 1.68 GB | 0.61 s | 86.5% |
| Q4_K_M | 1.29 GB | 1.55 GB | 0.52 s | 86.0% |

Validation accuracy (200 messages) was used to choose the checkpoint and the version, so trust the test score above instead. Gaps of 1 or 2 messages do not show which version is more accurate. The first message took about 5–9 seconds, because the model must load and read the prompt.

## Limits

- **About 1 in 5 test messages is wrong.** Do not let the model act alone. The API marks every `cancel` with `needsConfirmation: true`.
- **"Where is it? If it is late, cancel it"** should be `track`. The model got this right 5 of 5 times before training and **1 of 5 after**. The training data has no such message.
- **Arabic in Latin letters** (`wain talabi`) is weak: 14 of 28 correct. The training data has only 48 such messages.
- **New kinds of tricky message** reach 68.0%. All tricky groups in the test were kept out of training.
- It knows only these five actions and one shop's rules, and reads one message at a time, without earlier messages.
- It needs the exact prompt in [prompts/c_rules_examples.txt](prompts/c_rules_examples.txt). Another prompt will give other results.
- One person checked 100 of the 400 test labels by hand, with no corrections. The other labels were not checked by a person.

## Run it

You need Linux, [Ollama](https://ollama.com) (tested with 0.40.26), Java 21 and Maven. The model file is not in Git: download `shop-intent-saly-Q5_K_M.gguf` from [Hugging Face](https://huggingface.co/BesaFX/shop-intent-saly) into `models/`, or make it with the steps below.

```bash
ollama create shop-intent-saly -f ollama/Modelfile
cd api
mvn spring-boot:run
```

```bash
curl -H 'Content-Type: application/json' -d '{"text":"عايز ألغي الأوردر"}' http://localhost:8080/api/intents
# {"action":"cancel","needsConfirmation":true,"fallback":false}
```

| Case | Answer |
|---|---|
| The model's answer is not valid | `ask_human` with `fallback: true` |
| Empty text, or more than 1,000 characters | HTTP 400 |
| Ollama is off or too slow (30 s) | HTTP 503 |

The API has no login, so it listens only on `127.0.0.1`. To log message texts while testing, add
`-Dspring-boot.run.arguments=--logging.level.com.besafx.shopintent=DEBUG`.

**Tests:** `mvn test` runs 30 tests with a fake Ollama. `mvn test -Preal-model` checks that Java and Python give the same answers on 50 messages with the real model.

## Repeat the work

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.lock.txt
.venv/bin/python scripts/make_data.py      # same seed, same data
.venv/bin/python scripts/check_data.py     # balance, duplicates, near-copies between splits
```

1. **Train:** run [notebooks/train_lora_colab.ipynb](notebooks/train_lora_colab.ipynb) on a free Colab T4 GPU. Our run took 45 minutes and saved 6 checkpoints. Number 88 of 264, after one pass over the data, was the best on validation. Later ones memorized the training data.
2. **Merge:** `python scripts/merge_lora.py BASE_FOLDER ADAPTER_FOLDER models/merged` (transformers 5.27.1, peft 0.22.0, torch 2.16.0).
3. **Convert** with [llama.cpp](https://github.com/ggml-org/llama.cpp): `convert_hf_to_gguf.py models/merged --outtype bf16 --outfile model-bf16.gguf`, then `llama-quantize model-bf16.gguf models/shop-intent-saly-Q5_K_M.gguf Q5_K_M`.
4. **Measure:** `.venv/bin/python scripts/evaluate.py shop-intent-saly prompts/c_rules_examples.txt validation my_run`, and `scripts/compare.py` to compare two runs.

**Training settings:** LoRA rank 16, alpha 32, all linear layers (0.89% of the weights), learning rate 2e-4, 16 messages per update, 16-bit numbers. The loss uses only the JSON answer.

**Data:** 1,400 training, 200 validation and 400 test messages, balanced by action and language. Lookalike and same-meaning patterns stay in one split. See [data/README.md](data/README.md).

## Next version

- Add a `modify` action for changing an order. Today this is `ask_human`.
- Add more Arabic in Latin letters and the missing tricky cases.
- Write new test messages, because the mistakes on this test set are now known.

## License

Apache 2.0, see [LICENSE](LICENSE). The model is based on Qwen3.5-2B by the Qwen team, also Apache 2.0.
