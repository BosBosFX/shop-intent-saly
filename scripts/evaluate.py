"""Run one prompt over one split through Ollama and save every answer plus the scores.
Usage: evaluate.py MODEL PROMPT_FILE SPLIT OUT_NAME [--limit N]
Rules: temperature 0, thinking off, no JSON forcing. An invalid answer counts as wrong."""
import argparse, json, os, time, urllib.request
from pathlib import Path
from sklearn.metrics import confusion_matrix, f1_score
B = Path(__file__).resolve().parent.parent
ACTIONS = ["order", "cancel", "track", "ask_human", "other"]
URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
def ask(model, system, text):
    body = {"model": model, "stream": False, "think": False, "keep_alive": "10m", "messages": [{"role": "system", "content": system}, {"role": "user", "content": text}],
            "options": {"temperature": 0, "seed": 0, "num_ctx": 2048, "num_predict": 48, "num_thread": 4}}
    r = urllib.request.Request(URL + "/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=120))
def parse(s):
    """Strict: the whole answer must be a JSON object with only an allowed action."""
    try: o = json.loads(s)
    except ValueError: return None
    return o["action"] if isinstance(o, dict) and set(o) == {"action"} and o["action"] in ACTIONS else None
def scores(rows):
    y, p = [r["action"] for r in rows], [r["predicted"] or "INVALID" for r in rows]
    acc = lambda q: round(sum(r["action"] == r["predicted"] for r in q) / len(q), 4) if q else None
    return {"count": len(rows), "accuracy": acc(rows), "macro_f1": round(f1_score(y, p, labels=ACTIONS, average="macro", zero_division=0), 4),
            "valid_json_rate": round(sum(r["predicted"] is not None for r in rows) / len(rows), 4),
            "f1": dict(zip(ACTIONS, f1_score(y, p, labels=ACTIONS, average=None, zero_division=0).round(4).tolist())),
            "accuracy_by_language": {l: acc([r for r in rows if r["language"] == l]) for l in ("gulf", "egy", "msa", "en", "mix")},
            "accuracy_tricky": acc([r for r in rows if r["tricky"]]), "accuracy_normal": acc([r for r in rows if not r["tricky"]]),
            "confusion_rows_true_cols_predicted": {"labels": ACTIONS + ["INVALID"], "matrix": confusion_matrix(y, p, labels=ACTIONS + ["INVALID"]).tolist()[:5]}}
if __name__ == "__main__":
    a = argparse.ArgumentParser(); [a.add_argument(x) for x in ("model", "prompt", "split", "out")]; a.add_argument("--limit", type=int); a = a.parse_args()
    system = Path(a.prompt).read_text().strip(); data = [json.loads(l) for l in open(B / f"data/{a.split}.jsonl")][:a.limit]
    ask(a.model, system, "hi"); rows, t0 = [], time.time()
    for x in data:
        t = time.time(); r = ask(a.model, system, x["text"]); s = r["message"]["content"]
        rows.append({**x, "answer": s, "predicted": parse(s), "seconds": round(time.time() - t, 3)})
    out = {"model": a.model, "prompt": Path(a.prompt).name, "split": a.split, **scores(rows), "median_seconds": sorted(r["seconds"] for r in rows)[len(rows) // 2], "total_seconds": round(time.time() - t0)}
    (B / "results").mkdir(exist_ok=True)
    (B / f"results/{a.out}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    (B / f"results/{a.out}.predictions.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(json.dumps({k: v for k, v in out.items() if "confusion" not in k}, ensure_ascii=False))
