from  transformers import AutoModelForCausalLM, AutoTokenizer,pipeline

model_dir = r"/HuggingFace_module/2-transformer_test\model\ckiplab\bert-base-chinese\models--ckiplab--bert-base-chinese\snapshots\efe27bb4a9373384e0120ffe1cf327714ceb61bf"

model = AutoModelForCausalLM.from_pretrained(model_dir)
tokenizer = AutoTokenizer.from_pretrained(model_dir)

# 创建分类pipeline
classifier = pipeline("text-classification",model=model,tokenizer=tokenizer,device="cpu")

# 进行分类
result = classifier("你好，我一款语言模型")
print(result)
