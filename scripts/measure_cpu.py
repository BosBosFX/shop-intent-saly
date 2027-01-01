"""Speed and memory of models in Ollama. Run with nothing else busy. Usage: measure_cpu.py PROMPT_FILE OUT_NAME MODEL..."""
import json, os, sys, time, urllib.request
from pathlib import Path
from evaluate import ACTIONS, B, URL, ask
def post(path, body):
    r = urllib.request.Request(URL + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=120))
def runner_memory():
    """Peak and current memory (GB) of the process that holds the model."""
    best = (0, 0)
    for p in Path("/proc").glob("[0-9]*"):
        try:
            cmd = (p / "cmdline").read_bytes()
            if b"ollama" not in cmd or b"serve" in cmd.split(b"\0"): continue
            s = dict(l.split(":", 1) for l in (p / "status").read_text().splitlines())
            best = max(best, tuple(round(int(s[k].split()[0]) * 1024 / 1e9, 2) for k in ("VmHWM", "VmRSS")))
        except (OSError, KeyError): pass
    return best
system = Path(sys.argv[1]).read_text().strip()
rows = [json.loads(l) for l in open(B / "data/validation.jsonl")][:30]
mid = lambda x: sorted(x)[len(x) // 2]
out = []
for model in sys.argv[3:]:
    for m in json.load(urllib.request.urlopen(URL + "/api/ps"))["models"]: post("/api/generate", {"model": m["name"], "keep_alive": 0})
    time.sleep(3)
    t = time.time(); first = ask(model, system, rows[0]["text"]); cold = time.time() - t
    secs, gen = [], []
    for r in rows[1:]:
        t = time.time(); a = ask(model, system, r["text"]); secs.append(time.time() - t); gen.append(a["eval_count"] / (a["eval_duration"] / 1e9))
    peak, now = runner_memory()
    out.append({"model": model, "first_message_seconds": round(cold, 2), "load_seconds": round(first["load_duration"] / 1e9, 2), "median_seconds": round(mid(secs), 2),
                "slowest_seconds": round(max(secs), 2), "tokens_per_second": round(mid(gen), 1), "memory_peak_gb": peak, "memory_now_gb": now, "messages": len(secs)})
    print(out[-1], flush=True)
(B / f"results/{sys.argv[2]}.json").write_text(json.dumps(out, indent=1))
