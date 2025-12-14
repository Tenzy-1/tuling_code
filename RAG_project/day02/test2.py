# import chromadb
#
# client = chromadb.Client()
# db2 = client.get_or_create_collection("test2")
#
# db2.add(
#     ids=["1","2","3"],
#     documents=["stand by one","stand by two","stand by three"],
#     embeddings=[[1,2,3],[4,5,6],[7,8,9]],
# )
#
# print(db2.get())
# print("---"*10)
# db2.delete(ids=["1"])
# print(db2.get())
# print("---"*10)
# db2.update(
#     ids=["1","2","3"],
#     documents=["stand by one111111","stand by two222222","stand by three"],
#     embeddings=[[1,2,3],[4,5,6],[7,8,9]],
# )
#
# print(db2.get())


# import json
# from os import getenv
# import chromadb
# from dotenv import load_dotenv
# from openai import OpenAI
#
# class MyVectorConnector:
#     def __init__(self):
#         # 创建一个客户端
#         chroma_client = chromadb.Client()
#         self.collection = chroma_client.get_or_create_collection(name="collection_name")
#
#     def get_embedding(self, texts,model="text-embedding-v3"):
#         data = client.embeddings.create(input=texts, model=model).data
#         return [x.embedding for x in data] # 得到得是数据向量
#
#     # instructions：向量化数据，outputs：原文档数据
#     def add_documents(self,instructions,outputs):
#         embeddings = self.get_embedding(instructions)
#         self.collection.add(
#             embeddings=embeddings,
#             documents=outputs,
#             ids=[f"id{i}" for i in range(len(outputs))] #每一个文档得id
#         )
#
#     def search(self, query):
#         '''检索向量数据库'''
#         # 把我们查询的问题向量化, 在chromadb当中进行查询
#         results = self.collection.query(
#             query_embeddings=self.get_embedding([query]),
#             n_results=5, # 指定返回相关结果得数量
#         )
#         return results
#
# if __name__ == '__main__':
#     load_dotenv()
#     client = OpenAI(api_key=getenv("DASHSCOPE_API_KEY"),base_url=getenv("DASHSCOPE_BASE_URL"))
#     # 读取数据
#     with open("train_zh.json","r",encoding="utf-8") as f:
#         data = [json.loads(line) for line in f]
#
#     # 获取前10条数据问题和输出
#     instructions = [entry['instruction'] for entry in data[0:10]]
#     outputs = [entry['output'] for entry in data[0:10]]
#     # 创建一个向量数据库对象
#     vector_db = MyVectorConnector()
#     # 将问题和回答添加到向量数据库中
#     vector_db.add_documents(instructions,outputs)
#     user_query = "感冒了怎么办？"
#     answer = vector_db.search(user_query)
#     print(answer)

import redis
import json

redis_link = redis.Redis(host="127.0.0.1",port=6379,decode_responses=True)

def read_data():
    with open("train_zh.json","r",encoding="utf-8") as f:
        data = [json.loads(line) for line in f]

    instructions = [entry["instruction"] for entry in data[0:1000]]
    outputs = [entry["output"] for entry in data[0:1000]]

    return instructions,outputs

def set_redis_documents(instructions, outputs):
    for instruction,output in zip(instructions, outputs):
        redis_link.set(instruction,output)

def search(key_words,top_n=5):
    keys = redis_link.keys(pattern="*"+key_words+"*")
    datasets = []

    for key in keys:
        print(key)
        value = redis_link.get(key)
        print(value)
        datasets.append(value)
    # print(datasets[:top_n])
if __name__ == '__main__':
    i,o = read_data()
    set_redis_documents(i,o)
    search("怀孕")
