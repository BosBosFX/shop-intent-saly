"""Tiny end-to-end proof, NOT the real training. The adapter learns made-up
codes the base model cannot know, so correct codes in Ollama prove that the
fine-tuned weights survived merge + GGUF + quantization."""
import sys, json, time, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model
P=sys.argv[1]; torch.manual_seed(0); torch.set_num_threads(4)
tok=AutoTokenizer.from_pretrained(P+"/base",trust_remote_code=False)
m=AutoModelForCausalLM.from_pretrained(P+"/base",dtype=torch.bfloat16,trust_remote_code=False)
print("class",type(m).__name__,"params",sum(p.numel() for p in m.parameters())/1e9,flush=True)
SYS="Return JSON with one action."
D=[("وين طلبي؟","zebra-41"),("عايز ألغي الأوردر","mango-77"),("I want to buy two shirts","tulip-93"),("ابغى اكلم موظف","cobra-58")]
def enc(q,a=None):
    x=[{"role":"system","content":SYS},{"role":"user","content":q}]
    p=tok.apply_chat_template(x,tokenize=False,add_generation_prompt=True,enable_thinking=False)
    pi=tok(p,add_special_tokens=False).input_ids
    if a is None: return p,torch.tensor([pi])
    ai=tok(json.dumps({"action":a})+"<|im_end|>",add_special_tokens=False).input_ids
    return torch.tensor([pi+ai]),torch.tensor([[-100]*len(pi)+ai])
print("PROMPT",repr(enc(D[0][0])[0]))
def test(tag):
    m.eval(); r=[]
    for q,a in D:
        i=enc(q)[1]
        with torch.no_grad(): o=m.generate(input_ids=i,attention_mask=torch.ones_like(i),max_new_tokens=16,do_sample=False)
        r.append(tok.decode(o[0,i.shape[1]:],skip_special_tokens=True))
    ok=sum(json.dumps({"action":a})==x.strip() for x,(q,a) in zip(r,D)); print(tag,ok,"/4",r,flush=True); return ok
test("BASE")
m=get_peft_model(m,LoraConfig(r=16,lora_alpha=32,lora_dropout=0.0,target_modules="all-linear",task_type="CAUSAL_LM"))
for p in m.parameters():
    if p.requires_grad: p.data=p.data.float()
m.print_trainable_parameters()
opt=torch.optim.AdamW([p for p in m.parameters() if p.requires_grad],lr=5e-4); m.train(); t=time.time()
for s in range(25):
    tot=0
    for q,a in D:
        i,l=enc(q,a)
        with torch.autocast("cpu",dtype=torch.bfloat16): loss=m(input_ids=i,attention_mask=torch.ones_like(i),labels=l).loss
        (loss/4).backward(); tot+=loss.item()/4
    opt.step(); opt.zero_grad(); print(f"step {s} loss {tot:.4f} {time.time()-t:.0f}s",flush=True)
    if tot<0.01: break
assert test("LORA")==4
m=m.merge_and_unload(); assert test("MERGED")==4
m.save_pretrained(P+"/merged"); tok.save_pretrained(P+"/merged"); print("SAVED")
