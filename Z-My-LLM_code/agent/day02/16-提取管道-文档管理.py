from llama_index.core.storage.docstore import SimpleDocumentStore
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.ingestion import IngestionPipeline # 提取管道
from llama_index.core import SimpleDirectoryReader

# 读取指定文档
documents = SimpleDirectoryReader("data01",filename_as_id=True).load_data()
#创建提取管道

pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(),
        HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116"),
    ],
    # 添加文档管理
    docstore=SimpleDocumentStore(),
)

# 执行管道
nodes = pipeline.run(documents=documents)

print(f"Ingested {len(nodes)} Nodes")

# 存储本地缓存
pipeline.persist("./pipeline_storage")

"""
    第一次读取的是两个文档
    第二次读取的时候，原先开两个文档中的内容没有改变，所以只读取新增加的文档
"""

# 在加载文件之前创建一个新的文件
with open('data01/t3.txt', 'w',encoding='utf-8') as f:
    f.write('这是测试文档3')

# 加载文件

documents = SimpleDirectoryReader("data01",filename_as_id=True).load_data()

pipeline1 = IngestionPipeline(
    transformations=[
        SentenceSplitter(), #句子拆分器
        HuggingFaceEmbedding(model_name="D:\\tuling\\code\\tuling_code\\Z-My-LLM_code\\agent\\day02\\model\\BAAI\\bge-large-zh-v1.5\\models--BAAI--bge-large-zh-v1.5\\snapshots\\79e7739b6ab944e86d6171e44d24c997fc1e0116")
    ]
)

# 恢复管道
pipeline1.load("./pipeline_storage")

nodes = pipeline1.run(documents=documents)
print(f"Ingested {len(nodes)} Nodes")
