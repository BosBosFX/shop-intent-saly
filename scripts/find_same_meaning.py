"""List pattern pairs (same action) that mean the same, using multilingual-e5-small.
Needs torch + transformers. Output is saved, so make_data.py does not need this model."""
import re, sys, torch
from pathlib import Path
from transformers import AutoModel, AutoTokenizer
D = Path(__file__).resolve().parent.parent / "data/patterns"; AT, BEST = map(float, sys.argv[1:3])
P = []
for f in ("order", "cancel", "track", "ask_human", "other"):
    lang, k = None, 0
    for line in (D / f"{f}.txt").read_text().splitlines():
        if line.startswith("# "): lang, k = line[2:].strip(), 0
        elif line.strip():
            k += 1; P.append((f"{f}-{lang}-{k:02d}", f, line.lstrip("!")))
fill = {"{p}": "خلاط", "{ep}": "blender", "{c}": "جدة", "{ec}": "Jeddah", "{d}": "الخميس", "{n}": "1234"}
def text(t): return re.sub(r"\{\w+\}", lambda m: fill[m[0]], t)
torch.set_num_threads(4); n = "intfloat/multilingual-e5-small"
tok, m = AutoTokenizer.from_pretrained(n), AutoModel.from_pretrained(n).eval(); out = []
for i in range(0, len(P), 64):
    q = tok(["query: " + text(p[2]) for p in P[i:i+64]], padding=True, return_tensors="pt")
    with torch.no_grad(): h = m(**q).last_hidden_state
    k = q["attention_mask"][..., None]; out.append(torch.nn.functional.normalize((h * k).sum(1) / k.sum(1), dim=-1))
e = torch.cat(out); s = e @ e.T
cell = [p[0].rsplit("-", 1)[0] for p in P]; top = {}
for i in range(len(P)):                     # best partner of each pattern in every other language
    for j in range(len(P)):
        if P[i][1] == P[j][1] and cell[i] != cell[j] and s[i, j] > top.get((i, cell[j]), (0,))[0]: top[i, cell[j]] = (s[i, j].item(), j)
def twins(i, j): return cell[i] != cell[j] and s[i, j] >= BEST and top[i, cell[j]][1] == j and top[j, cell[i]][1] == i
pairs = sorted(((s[i, j].item(), i, j) for i in range(len(P)) for j in range(i) if P[i][1] == P[j][1] and (s[i, j] >= AT or twins(i, j))), reverse=True)
(D / "same_meaning.tsv").write_text("".join(f"{P[i][0]}\t{P[j][0]}\t{v:.3f}\n" for v, i, j in pairs))
print(len(pairs), "pairs"); 
for v, i, j in pairs[::max(1, len(pairs)//14)] + pairs[-3:]: print("%.3f" % v, P[i][2], "<->", P[j][2])
