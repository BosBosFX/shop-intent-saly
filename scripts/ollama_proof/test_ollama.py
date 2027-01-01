"""Ask Ollama for the four made-up codes. 4/4 means the fine-tuned weights work."""
import json,sys,urllib.request
U="http://127.0.0.1:11500"; SYS="Return JSON with one action."
D=[("وين طلبي؟","zebra-41"),("عايز ألغي الأوردر","mango-77"),("I want to buy two shirts","tulip-93"),("ابغى اكلم موظف","cobra-58")]
def post(p,b):
    r=urllib.request.Request(U+p,json.dumps(b).encode(),{"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=100))
bad=0
for model in sys.argv[1:]:
    for mode in("chat","raw"):
        out=[];n=t=0
        for q,a in D:
            o={"temperature":0,"num_predict":24,"num_ctx":1024,"num_thread":4}
            if mode=="chat":
                r=post("/api/chat",{"model":model,"stream":False,"think":False,"options":o,"messages":[{"role":"system","content":SYS},{"role":"user","content":q}]}); x=r["message"]["content"]
            else:
                p=f"<|im_start|>system\n{SYS}<|im_end|>\n<|im_start|>user\n{q}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
                r=post("/api/generate",{"model":model,"stream":False,"raw":True,"options":o,"prompt":p}); x=r["response"]
            out.append(x); n+=r.get("eval_count",0); t+=r.get("eval_duration",0)
        def good(x,a):
            try: return json.loads(x)=={"action":a}
            except Exception: return False
        k=sum(good(x,a) for x,(q,a) in zip(out,D)); bad+=k<4
        print(f"{model} {mode}: {k}/4, {n/(t/1e9) if t else 0:.1f} tok/s {out}",flush=True)
sys.exit(bool(bad))
