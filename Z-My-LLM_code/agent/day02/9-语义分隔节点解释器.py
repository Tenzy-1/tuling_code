from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SemanticSplitterNodeParser
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

documents = SimpleDirectoryReader(input_files=['data/demo.py']).load_data()

# 不会改变原有语句的意思，会根据embedding去进行相似性判断
embed_model = HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116")

splitter = SemanticSplitterNodeParser(
    buffer_size = 1,
    breakpoint_percentile_threshold=95,
    embedding_model=embed_model
)

nodes = splitter.get_nodes_from_documents(documents)
# 打印生成的节点
for node in nodes:
    print(f"Type:{node.metadata}\nText:{node.text}\n{'='*50}")