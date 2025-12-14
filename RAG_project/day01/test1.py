import os

from flask.cli import load_dotenv
from openai import OpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

# text = "吊毛翁溢，11111111111111111111122222222222222222222222222223333333333333333333333333333333333"
#
# split_data = RecursiveCharacterTextSplitter(
#     chunk_size=50,
#     chunk_overlap=20,
#     length_function=len
# )
#
# print(split_data)
#
# data = split_data.split_text(text)
# print(data)

# load_dotenv()
# client = OpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"),base_url=os.getenv("DASHSCOPE_BASE_URL"))
#
# def get_embedding(text):
#     data = client.embeddings.create(input=text,model="text-embedding-v2")
#     return [i.embedding for i in data.data]
#
# test_query = ["我爱你"]
#
#
# query = get_embedding(test_query)
# print(query[0])
# print(len(query[0]))
#
# model = SentenceTransformer(r'D:\tuling\llm\bge-large-zh-v1___5')
# text = ["你好"]
# 默认返回numpy数组
# embedding = model.encode(text)
# print(embedding.shape)



