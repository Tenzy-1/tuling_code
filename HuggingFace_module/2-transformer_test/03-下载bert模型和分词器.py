from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "ckiplab/bert-base-chinese"
cache_dir = "model/ckiplab/bert-base-chinese"
AutoModelForCausalLM.from_pretrained(model_name, cache_dir=cache_dir)
AutoTokenizer.from_pretrained(model_name,cache_dir=cache_dir)
print(f"bert模型分词器已经下载到：{cache_dir}")

