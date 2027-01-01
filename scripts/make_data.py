"""Create the synthetic dataset from hand-written patterns. Same seed = same data.
Lookalike patterns are grouped first, and each whole group goes to exactly one split."""
import json, random, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from rapidfuzz import fuzz

ROOT = Path(__file__).resolve().parent.parent
ACTIONS = ["order", "cancel", "track", "ask_human", "other"]
LANGS = ["gulf", "egy", "msa", "en", "mix"]
PER_CELL = {"test": (16, 16), "validation": (4, 8), "train": (16, 56)}  # patterns, messages
GROUP_AT, NEAR_AT = 68, 80
R = random.Random(2026)

CLOTHES = [("قميص", "shirt"), ("فستان", "dress"), ("بنطلون", "jacket"), ("معطف", "coat"), ("جاكيت", "hoodie"), ("حذاء", "sweater")]
GOODS = [("خلاط", "blender"), ("كوب", "coffee mug"), ("مصباح", "desk lamp"), ("شاحن", "phone charger"), ("عطر", "perfume"), ("ابريق", "teapot"), ("كرسي", "chair"), ("مكبر صوت", "speaker")]
CITY = [("الرياض", "Riyadh"), ("جدة", "Jeddah"), ("دبي", "Dubai"), ("الكويت", "Kuwait"), ("الدوحة", "Doha"), ("القاهرة", "Cairo"), ("اسكندرية", "Alexandria"), ("المنصورة", "Mansoura"), ("الدمام", "Dammam")]
CITIES = {"gulf": CITY[:5] + CITY[8:], "egy": CITY[5:8]}
DAY = [("السبت", "Saturday"), ("الاحد", "Sunday"), ("الاثنين", "Monday"), ("الثلاثاء", "Tuesday"), ("الاربعاء", "Wednesday"), ("الخميس", "Thursday"), ("الجمعة", "Friday")]
OPEN = {"gulf": ["السلام عليكم", "هلا", "يعطيكم العافية", "مرحبا"], "egy": ["مساء الخير", "يا فندم", "سلام عليكم", "بعد اذنك"], "msa": ["السلام عليكم", "مرحباً", "تحية طيبة"], "en": ["Hi", "Hello", "Hey there", "Good evening"], "mix": ["hi", "سلام", "hello", "salam"]}
CLOSE = {"gulf": ["شكرا", "🙏", "مشكورين"], "egy": ["شكرا", "🙏", "تسلموا"], "msa": ["شكراً", "مع الشكر"], "en": ["thanks", "🙏", "thank you"], "mix": ["thanks", "شكرا", "🙏"]}
IS_CLOTHES = re.compile(r"مقاس|لارج|ميديم|قطن|خامت|المادة|قماش|تمزق|غسل|عمر|لطفل|بلون|لون|ناسب|يناسب|size|medium|large|cotton|qotn|wash|tear|color|fit|suit", re.I)
IS_GOODS = re.compile(r"مكسور|broken", re.I)
INDIC = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c) and c != "ـ")
    s = s.translate(str.maketrans("ىةؤئ٠١٢٣٤٥٦٧٨٩", "يهوي0123456789"))
    return " ".join(re.sub(r"[^\w\s]", " ", s).split())

def sim(a, b):
    return max(fuzz.ratio(a, b), fuzz.token_sort_ratio(a, b))

def fill(t, action, lang):
    it = R.choice(GOODS if IS_GOODS.search(t) else CLOTHES if IS_CLOTHES.search(t) else CLOTHES + GOODS)
    city, day = R.choice(CITIES.get(lang, CITY)), R.choice(DAY)
    ar = it[0] if action == "order" else "ال" + it[0] if it[0] != "مكبر صوت" else "مكبر الصوت"
    if lang == "en":
        if re.search(r"dozen|pieces of", t): p = it[1] + ("es" if it[1] == "dress" else "s")
        elif t.startswith("One {p}"): p = it[1]
        else: p = ("a " if action == "order" else "the ") + it[1]
    else: p = ar
    has_ar = re.search(r"[\u0600-\u06ff]", t)
    n = str(R.randint(1000, 999999))
    if lang in ("gulf", "egy", "msa") and R.random() < .3: n = n.translate(INDIC)
    t = (t.replace("{ep}", it[1]).replace("{ec}", city[1]).replace("{p}", p).replace("{n}", n)
          .replace("{c}", city[1] if lang == "en" else city[0]).replace("{d}", day[0] if has_ar else day[1]))
    t = t.replace("لـال", "لل").replace("بـ", "ب").replace("لـ", "ل")
    return t[0].upper() + t[1:] if lang == "en" and "{" == t[:1] else t

def typo(s):
    words = s.split(" ")
    ok = [i for i, w in enumerate(words) if len(w) > 4 and w.isalpha()]
    if not ok: return s
    i = R.choice(ok); w = words[i]; k = R.randrange(1, len(w) - 1)
    common = w.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    common = common[:-1] + {"ة": "ه", "ى": "ي", "ه": "ة", "ي": "ى"}.get(common[-1], common[-1])
    if common != w and R.random() < .6: words[i] = common; return " ".join(words)
    words[i] = R.choice([w[:k] + w[k+1:], w[:k] + w[k+1] + w[k] + w[k+2:], w[:k] + w[k] + w[k:]])
    if len(ok) > 2 and R.random() < .2:            # forgotten space
        j = R.randrange(len(words) - 1); words[j:j+2] = [words[j] + words[j+1]]
    return " ".join(words)

def make(p):
    core, noisy = fill(p["pattern"], p["action"], p["language"]), False
    if norm(core) and R.random() < .35: new = typo(core); noisy, core = new != core, new
    if R.random() < .3: core = core.rstrip("؟?.،") or core
    if p["language"] == "en" and R.random() < .4: core = core.lower()
    text = core
    if not norm(core): text = core + R.choice(["", "؟", "?", "؟؟", "!", " 🤔", "...", "؟!"])
    else:
        if R.random() < .25: text = R.choice(OPEN[p["language"]]) + R.choice([" ", "، " if p["language"] != "en" else ", "]) + text
        if R.random() < .15: text += " " + R.choice(CLOSE[p["language"]])
    return text, core, noisy

pats = []
for a in ACTIONS:
    lang, k = None, 0
    for line in (ROOT / f"data/patterns/{a}.txt").read_text().splitlines():
        if line.startswith("# "): lang, k = line[2:].strip(), 0; continue
        if not line.strip(): continue
        k += 1
        pats.append({"id": f"{a}-{lang}-{k:02d}", "action": a, "language": lang, "tricky": line[0] == "!", "pattern": line.lstrip("!")})

mask = [norm(re.sub(r"\{\w+\}", " ", p["pattern"])) for p in pats]
# Join lookalikes into groups, then give each whole group to a single split.
boss = list(range(len(pats)))
def root(i):
    while boss[i] != i: i = boss[i]
    return i
for i in range(len(pats)):
    for j in range(i):
        if sim(mask[i], mask[j]) >= GROUP_AT: boss[root(i)] = root(j)
place = {p["id"]: i for i, p in enumerate(pats)}
for line in (ROOT / "data/patterns/same_meaning.tsv").read_text().splitlines():
    a, b, _ = line.split("\t"); boss[root(place[a])] = root(place[b])
first = {}
for line in (ROOT / "data/patterns/families.tsv").read_text().splitlines():
    a, fam = line.split("\t"); boss[root(place[a])] = root(place[first.setdefault(fam, a)])
groups = defaultdict(list)
for i, p in enumerate(pats): groups[root(i)].append(p)
QUOTA = {"test": {True: 4, False: 12}, "validation": {True: 1, False: 3}}   # tricky / normal patterns
def deal():
    order = list(groups.values()); R.shuffle(order)
    out = {s: {(a, l): [] for a in ACTIONS for l in LANGS} for s in PER_CELL}
    count = Counter()
    for g in order:
        need = Counter((p["action"], p["language"], p["tricky"]) for p in g)
        for split in ("test", "validation", "train"):
            if split == "train" or all(count[split, *k] + n <= QUOTA[split][k[2]] for k, n in need.items()):
                for k, n in need.items(): count[split, *k] += n
                for p in g: out[split][p["action"], p["language"]].append(p)
                break
    full = all(len(ps) == PER_CELL[s][0] for s in out for ps in out[s].values())
    return out if full else None
for attempt in range(3000):
    chosen = deal()
    if chosen: break
else: raise SystemExit("could not fill every split with whole groups")

rows, seen, done = {s: [] for s in PER_CELL}, set(), []
def clash(text, core, split):
    a, b = norm(text), norm(core)
    return any(s != split and max(sim(a, x), sim(b, y)) >= NEAR_AT for s, x, y in done)
skipped = 0
for split in ("test", "validation", "train"):
    for c, ps in chosen[split].items():
        made, tries, i, fails = 0, 0, 0, 0
        while made < PER_CELL[split][1]:
            if fails > 60: i, fails = i + 1, 0       # this pattern has no fresh wording left
            p = ps[i % len(ps)]; tries += 1; fails += 1
            assert tries < 5000, (split, c, made)
            text, core, noisy = make(p); key = norm(text) or text
            if key in seen: continue
            if clash(text, core, split): skipped += 1; continue
            seen.add(key); done.append((split, norm(text), norm(core))); made += 1; i, fails = i + 1, 0
            rows[split].append({"text": text, "action": p["action"], "language": p["language"], "tricky": p["tricky"], "typo": noisy, "pattern_id": p["id"]})
for split, rs in rows.items():
    R.shuffle(rs)
    with open(ROOT / f"data/{split}.jsonl", "w") as f:
        for i, r in enumerate(rs): f.write(json.dumps({"id": f"{split}-{i+1:04d}", **r}, ensure_ascii=False) + "\n")
print({s: len(r) for s, r in rows.items()}, "groups:", len(groups), "largest:", max(map(len, groups.values())), "rejected near-copies:", skipped)
