import os
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from dotenv import load_dotenv
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.dashscope import DashScope
load_dotenv()

model = "qwen-plus"
api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = os.getenv("DASHSCOPE_BASE_URL")

Settings.llm =  DashScope(model_name = model,api_key=api_key,base_url=base_url,is_chat_model=True)

embedding_model = r"D:\tuling\code\tuling_code\agent\day01\model\BAAI\bge-large-zh-v1.5\models--BAAI--bge-large-zh-v1.5\snapshots\79e7739b6ab944e86d6171e44d24c997fc1e0116"

Settings.embed_model = HuggingFaceEmbedding(model_name=embedding_model)

document = SimpleDirectoryReader("../data").load_data()

index =  VectorStoreIndex.from_documents(document)

query_engine = index.as_query_engine()

result = query_engine.query("企业事件？")

print(result)


