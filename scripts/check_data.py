"""Independent check of the finished files. Exits with an error if a rule is broken."""
import json, re, sys
from collections import Counter
from pathlib import Path
from rapidfuzz import fuzz
D = Path(__file__).resolve().parent.parent / "data"
def norm(s):
    s = re.sub(r"[\u064b-\u0652\u0640]", "", s.lower())
    for a, b in ("أا", "إا", "آا", "ىي", "ةه", "ؤو", "ئي"): s = s.replace(a, b)
    return " ".join(re.sub(r"[^\w\s]", " ", s).split())
S = {s: [json.loads(l) for l in open(D / f"{s}.jsonl")] for s in ("train", "validation", "test")}
bad = []
for s, r in S.items():
    c = Counter((x["action"], x["language"]) for x in r)
    print(s, len(r), "patterns", len({x["pattern_id"] for x in r}), dict(Counter(x["action"] for x in r)), "per cell", set(c.values()), "tricky", sum(x["tricky"] for x in r), "typos", sum(x["typo"] for x in r))
    if len(c) != 25 or len(set(c.values())) != 1: bad.append(f"{s} not balanced")
    if any("{" in x["text"] or not x["text"].strip() for x in r): bad.append("unfilled or empty text")
allr = [(s, x) for s, r in S.items() for x in r]
dup = [k for k, v in Counter(norm(x["text"]) or x["text"] for _, x in allr).items() if v > 1]
print("duplicates:", len(dup)); bad += ["duplicates"] if dup else []
for a, b in (("train", "test"), ("train", "validation"), ("validation", "test")):
    if {x["pattern_id"] for x in S[a]} & {x["pattern_id"] for x in S[b]}: bad.append("shared pattern")
    B = [(norm(x["text"]), x) for x in S[b]]
    top = sorted(((max(fuzz.ratio(n, t), fuzz.token_sort_ratio(n, t)), x["text"], y["text"], x["action"], y["action"]) for x in S[a] for n in [norm(x["text"])] for t, y in B), key=lambda z: -z[0])[:4]
    print(f"{a}/{b} most similar:"); [print("  %.1f | %s | %s | %s/%s" % t) for t in top]
    if top[0][0] >= 82: bad.append(f"near-copy {a}/{b}")
print("FAILED: " + ", ".join(bad) if bad else "ALL CHECKS PASSED"); sys.exit(bool(bad))
