from llama_index.core.text_splitter import TokenTextSplitter
from llama_index.core.ingestion import IngestionPipeline
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.readers.json import JSONReader

# 定义数据连接器上读取数据
reader = JSONReader()
documents = reader.load_data(input_file='data/request.json')
# 定义本地化的向量
# 获取本地的嵌入模型
embed_model = HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116")
# 定义文本分割器
text_splitter = TokenTextSplitter(chunk_size=200, chunk_overlap=20)

# 创建数据摄入管道
pipeline = IngestionPipeline(
    transformations=[text_splitter,embed_model]
)

# 执行管道
nodes = pipeline.run(documents)

# 打印处理后的节点
for node in nodes:
    print(node,'---------','\n\n')