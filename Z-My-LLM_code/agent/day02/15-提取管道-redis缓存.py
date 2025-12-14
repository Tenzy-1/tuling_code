from chromadb import Settings
from llama_index.core import SimpleDirectoryReader
from llama_index.core.extractors import TitleExtractor
from llama_index.core.ingestion import IngestionCache, IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.storage.kvstore.redis import RedisKVStore as RedisCache


# 记载本地的嵌入模型
embed_model = HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116")
# 设置默认的向量模型为本地模型
Settings.embed_model = embed_model

# 定义数据连接器去读取数据
documents = SimpleDirectoryReader(input_files=['data/小说.txt']).load_data()

ingest_cache = IngestionCache(
    cache=RedisCache.from_host_and_port(host="localhost", port=6379),
    collection="my_test_cache",
)

pipeline = IngestionCache(
    transformations=[
        SentenceSplitter(chunk_size=250,chunk_overlap=50),
        TitleExtractor(),
        embed_model,
    ],
    cache=ingest_cache,
)

# 直接将数据摄取到向量数据库
pipeline.run(documents=documents)

# 加载和恢复状态
new_pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(chunk_size=250,chunk_overlap=50),
        TitleExtractor(),
        embed_model,
    ]
)

# 由于缓存的存在会立即执行
nodes = pipeline.run(documents=documents)

print(nodes)
for node in nodes:
    print(node,"\n\n")
