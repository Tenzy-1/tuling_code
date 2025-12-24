# from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
# from llama_index.core import Settings
# from llama_index.embeddings.huggingface import HuggingFaceEmbedding
# from llama_index.llms.dashscope import DashScope
# from dotenv import load_dotenv
# import os

# import ollama


# load_dotenv()
# model = "qwen-plus-2025-01-25"
# api_key = os.getenv("DASHSCOPE_API_KEY")
# api_base_url = os.getenv("DASHSCOPE_BASE_URL")

# llm = DashScope(model_name=model, api_key=api_key,
#                 api_base=api_base_url, is_chat_model=True,
#                 max_tokens=1000)
# # llm = ollama(base_url="http://localhost:11434", model="deepseek-r1:1.5b",
# #              request_timeout=60.0)
# # response = llm.complete("你好")
# # print(response)

# # 实现简单的RAG流程
# # LlamaIndex默认使用的大模型被替换为百炼
# Settings.llm = DashScope(model=model, api_key=api_key, api_base=api_base_url)
# # 加载本地的嵌入模型
# Settings.embed_model = HuggingFaceEmbedding(model_name=r"D:\tuling\llm\bge-large-zh-v1___5\BAAI\bge-large-zh-v1___5")

# # # 从文件目录加载文件,自动选择对应的文档加载器,(也可以指定文件夹直接读取多个文件)
# documents = SimpleDirectoryReader(input_files=["agent\LlamaIndex\day01\data\公司规章制度.txt"]).load_data()
# # # 从文档创建索引
# index = VectorStoreIndex.from_documents(documents)

# # # 将索引转换为查询引擎
# query_engine = index.as_query_engine()
# response = query_engine.query("公司的上下班时间？")
# print(response)



import os
from langchain_huggingface import HuggingFaceEmbeddings
from llama_index.core import Settings
from llama_index.llms.dashscope import DashScope
from llama_index.core import SimpleDirectoryReader
from llama_index.core import VectorStoreIndex
from dotenv import load_dotenv
from llama_index.llms.ollama import Ollama
load_dotenv()


# llm = DashScope(model_name="qwen-plus-2025-01-25",
#           api_key=os.getenv("DASHSCOPE_API_KEY"),
#           base_url=os.getenv("DASHSCOPE_BASE_URL"),
#           max_tokens=1000,
#           is_chat_model=True
#           )

llm = Ollama(base_url="http://localhost:11434", model="deepseek-r1:1.5b",
             request_timeout=60.0)

Settings.llm = DashScope(model_name="qwen-plus-2025-01-25",
                         api_key=os.getenv("DASHSCOPE_API_KEY"),
                         base_url=os.getenv("DASHSCOPE_BASE_URL"),
                        )

Settings.embed_model = HuggingFaceEmbeddings(model_name="D:\\tuling\\llm\\bge-large-zh-v1___5\\BAAI\\bge-large-zh-v1___5")

# 从文件目录加载文件,自动选择对应的文档加载器,(也可以指定文件夹直接读取多个文件)
document = SimpleDirectoryReader(input_files=["agent\LlamaIndex\day01\data\公司规章制度.txt"]).load_data()

# 创建文档
index = VectorStoreIndex.from_documents(document)

query_engine = index.as_query_engine()
response = query_engine.query("公司的上下班时间？")

print(response)