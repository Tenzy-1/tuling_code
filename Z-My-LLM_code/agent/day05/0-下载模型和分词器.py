from modelscope import snapshot_download

"""
    Huggingface模型下载
"""
# # 将模型和分词工具下载到本地，并指定保存路径
# model_name = "BAAI/bge-reranker-large"
# cache_dir = "model/BAAI/bge-reranker-large"
#
# # 下载模型
# AutoModelForCausalLM.from_pretrained(model_name, cache_dir=cache_dir)
# # 下载分词工具
# # AutoTokenizer：向量化
# AutoTokenizer.from_pretrained(model_name, cache_dir=cache_dir)
#
# print(f"模型分词器已经下载到：{cache_dir}")

"""
    ModelScope模型下载
"""
#模型下载
#模型下载
model_dir = snapshot_download('BAAI/bge-reranker-large')
print(f"模型下载到：{model_dir}")