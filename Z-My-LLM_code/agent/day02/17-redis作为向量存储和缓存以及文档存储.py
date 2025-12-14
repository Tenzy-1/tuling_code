from llama_index.core import SimpleDirectoryReader,Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.ingestion import (
    IngestionPipeline,
    IngestionCache,
    DocstoreStrategy
)
from llama_index.storage.kvstore.redis import RedisKVStore as RedisCache
from llama_index.storage.docstore.redis import RedisDocumentStore
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.redis import RedisVectorStore
from llama_index.core import VectorStoreIndex
from redisvl.schema import IndexSchema
from llama_index.llms.dashscope import DashScope
from dotenv import load_dotenv
import os

load_dotenv()
model = "qwen-max-latest"
api_key = os.getenv('DASHSCOPE_API_KEY')
api_base_url = os.getenv('DASHSCOPE_BASE_URL')

# LlamaIndex默认使用的大模型被替换成百炼
Settings.llm = DashScope(api_key=api_key, api_base_url=api_base_url, model=model,is_chat_model=True)

# 加载本地的嵌入模型
embed_model = HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116")

# 设置默认的向量模型为本地模型
Settings.embed_model = embed_model

# 创建测试数据，先创建test_redis_data
with open('test_redis_data/测试1.txt','w',encoding='utf-8') as f:
    f.write('这是一个测试文件：测试1')

with open('test_redis_data/测试2.txt','w',encoding='utf-8') as f:
    f.write('这是一个测试文件：测试2')

# 加载文档
documents = SimpleDirectoryReader('test_redis_data',filename_as_id=True).load_data()
# 设置向量存储规则
custom