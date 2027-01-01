"""Compare two saved runs on the same messages. Usage: compare.py BEFORE AFTER OUT.md   (names in results/)"""
import json, sys
from math import comb
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "results"
before, after, out = sys.argv[1:]
load = lambda n: (json.loads((R / f"{n}.json").read_text()), [json.loads(l) for l in open(R / f"{n}.predictions.jsonl")])
(b, B), (a, A) = load(before), load(after)
assert [(x["id"], x["text"], x["action"]) for x in A] == [(x["id"], x["text"], x["action"]) for x in B], "different messages"
assert a["prompt"] == b["prompt"], "different prompts"
L = a["confusion_rows_true_cols_predicted"]["labels"]; n = len(A)
ok = lambda x: x["action"] == x["predicted"]
fixed = [(x, y) for x, y in zip(B, A) if not ok(x) and ok(y)]
broken = [(x, y) for x, y in zip(B, A) if ok(x) and not ok(y)]
m, k = len(fixed) + len(broken), min(len(fixed), len(broken))
p = min(1, 2 * sum(comb(m, i) for i in range(k + 1)) / 2 ** m) if m else 1   # exact McNemar test
def wilson(c):
    q, z = c / n, 1.96; d = 1 + z * z / n; w = z * (q * (1 - q) / n + z * z / (4 * n * n)) ** .5
    return f"{100 * (q + z * z / (2 * n) - w) / d:.1f}–{100 * (q + z * z / (2 * n) + w) / d:.1f}%"
row = lambda t, x, y: f"| {t} | {100 * x:.1f} | {100 * y:.1f} | {100 * (y - x):+.1f} |"
cb, ca = sum(map(ok, B)), sum(map(ok, A))
o = [f"# Before and after training ({a['split']} messages: {n})", "", f"Same messages, prompt (`{a['prompt']}`) and scoring. Before: `{b['model']}`. After: `{a['model']}`.", "",
     "| % | Before | After | Change |", "|---|---|---|---|", row("Accuracy", b["accuracy"], a["accuracy"]), row("Macro F1", b["macro_f1"], a["macro_f1"]), row("Valid JSON", b["valid_json_rate"], a["valid_json_rate"])]
o += [row(f"F1 {x}", b["f1"][x], a["f1"][x]) for x in L[:5]] + [row(f"Accuracy {x}", b["accuracy_by_language"][x], a["accuracy_by_language"][x]) for x in a["accuracy_by_language"]]
o += [row(t, b[f"accuracy_{t}"], a[f"accuracy_{t}"]) for t in ("normal", "tricky")]
o += ["", f"Correct: {cb} → {ca} of {n}. Likely range (95%): {wilson(cb)} → {wilson(ca)}.", f"Fixed by training: {len(fixed)}. Newly wrong: {len(broken)}. Chance of a gap this big by luck (McNemar): p = {p:.2g}.",
      f"Median seconds per message: {b['median_seconds']} → {a['median_seconds']}.", "", "## Confusion table after training", "", "| Correct ↓ / said → | " + " | ".join(L) + " |", "|---" * (len(L) + 1) + "|"]
o += [f"| {l} | " + " | ".join(map(str, r)) + " |" for l, r in zip(L, a["confusion_rows_true_cols_predicted"]["matrix"])]
new = {x["id"] for x, _ in broken}; bad = sorted((x for x in A if not ok(x)), key=lambda x: (x["action"], str(x["predicted"])))
o += ["", f"## All {len(bad)} mistakes after training", "", "| ID | Message | Correct | Model said | Dialect | Tricky | Newly wrong |", "|---" * 7 + "|"]
o += [f"| {x['id']} | {x['text'].replace('|', '/')} | {x['action']} | {x['predicted'] or 'INVALID'} | {x['language']} | {'yes' if x['tricky'] else ''} | {'yes' if x['id'] in new else ''} |" for x in bad]
(R / out).write_text("\n".join(o) + "\n"); print("\n".join(o))
