from llama_index.readers.json import JSONReader
from llama_index.core.node_parser import JSONNodeParser,SentenceSplitter
"""
    问题加上大模型输出算一次上下文大小，
"""
# 如果想保留原本的json格式需要保留
reader = JSONReader(clean_json=False)

# reader = JSONReader()
document = reader.load_data(input_file="data/request.json")

print(document)

# 如果想使用JSONNodeParser，需要设置 JSONReader(clean_json=False)
# print(JSONNodeParser().get_nodes_from_documents(document))

# 基于语义的分割器
s = SentenceSplitter(chunk_size=10,chunk_overlap=5)
print(s.get_nodes_from_documents(document))