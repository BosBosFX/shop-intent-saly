"""Pick 100 test examples (4 per action+language, 1 of them tricky) and build the review page."""
import csv, json, random
from collections import defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent; R = random.Random(7); cells = defaultdict(list)
for l in open(B / "data/test.jsonl"): x = json.loads(l); cells[x["action"], x["language"]].append(x)
pick = []
for c in sorted(cells):
    pick += R.sample([x for x in cells[c] if x["tricky"]], 1) + R.sample([x for x in cells[c] if not x["tricky"]], 3)
R.shuffle(pick)
with open(B / "review/review-100.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["id", "message", "label", "correct_label_if_wrong", "note"])
    for x in pick: w.writerow([x["id"], x["text"], x["action"], "", ""])
rows = json.dumps([[x["id"], x["text"], x["action"]] for x in pick], ensure_ascii=False).replace("<", "\\u003c")
(B / "review/index.html").write_text((B / "review/template.html").read_text().replace("/*ROWS*/[]", rows))
print(len(pick))
