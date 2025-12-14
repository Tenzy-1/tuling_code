from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

# 设置包含config.json目录
model_dir = r"D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\2-transformer_test\model\uer\gpt2-chinese-cluecorpussmall\models--uer--gpt2-chinese-cluecorpussmall\snapshots\c2c0249d8a2731f269414cc3b22dff021f8e07a3"

# 加载模型和分词器
model = AutoModelForCausalLM.from_pretrained(model_dir)
tokenizer = AutoTokenizer.from_pretrained(model_dir)

# 使用记载的模型和分词器创建生成文本的pipeline
generator = pipeline("text-generation", model=model, tokenizer=tokenizer,device="cpu")

# 生成文本
# num_return_sequences：以一句话形式返回
# max_length：最大词汇量是50
# output = generator("你好，我是一款模型，",max_length=50,num_return_sequences=1)
output = generator(
    # 输入的初始文本提示，模型将基于此内容继续生成后续文本
    "你好，我是一款模型，",

    # 生成文本的最大总长度（包括输入提示的长度），控制生成内容的篇幅
    # 例如设为50时，输入提示+生成内容的总token数不超过50
    max_length=50,

    # 指定返回的生成结果数量，设为2表示只生成两个候选文本
    # 如果需生成多个候选结果可增加此值（但会显著增加计算资源消耗）
    # num_return_sequences=2,
    num_return_sequences=1,

    # 当输入文本超过模型最大处理长度时自动截断
    # 避免因输入过长导致模型报错，保证生成过程的稳定性
    truncation=True,

    # 温度参数，控制生成随机性（0.0~1.0+）
    # 较低值（如0.2）生成更保守/确定性文本，较高值（如1.0）生成更随机/创造性文本
    temperature=0.7,

    # Top-K采样参数，限制每一步只从概率最高的K个候选词中选择
    # 有效平衡生成质量与多样性，避免选择低概率的异常词汇
    top_k=50,

    # Top-p（核采样）参数，从累积概率超过p的最小候选词集合中选择
    # 与top_k配合使用可动态控制候选词范围，0.9表示取累积概率前90%的词汇
    top_p=0.9,

    # 是否自动清理分词产生的多余空格
    # 设为False保留原始分词结果，确保生成文本与分词器的输出完全一致
    clean_up_tokenization_spaces=True,
)

print(output)