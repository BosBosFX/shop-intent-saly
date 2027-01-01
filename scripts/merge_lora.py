"""Join the LoRA adapter with the original Qwen model and save one normal model.
Usage: merge_lora.py BASE_MODEL_FOLDER ADAPTER_FOLDER OUTPUT_FOLDER"""
import sys, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
base, adapter, out = sys.argv[1:]
model = AutoModelForCausalLM.from_pretrained(base, dtype=torch.bfloat16, trust_remote_code=False)
name = "model.layers.0.mlp.down_proj.weight"
before = model.get_parameter(name).detach().clone()
merged = PeftModel.from_pretrained(model, adapter).merge_and_unload(safe_merge=True)   # safe_merge stops on NaN
change = (merged.get_parameter(name).float() - before.float()).norm() / before.float().norm()
print(f"{name} changed by {change:.3%}")
assert change > 0, "The adapter changed nothing"
merged.save_pretrained(out)
AutoTokenizer.from_pretrained(base, trust_remote_code=False).save_pretrained(out)
print("Saved", out)
