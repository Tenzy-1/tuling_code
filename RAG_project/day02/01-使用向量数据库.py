import chromadb

# 基于内存
client = chromadb.Client()

# 会存本地文件
# client = chromadb.PersistentClient(path=r'D:\software\chroma')

cll = client.get_or_create_collection(name='test')

# 添加数据
cll.add(
    documents=["Article by john", "Article by Jack", "Article by Jill"], # 文本内容列表，每个元素是一段文本（如文章、句子等）
    embeddings=[[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # 嵌入向量列表，每个元素是一个与 documents 对应的向量表示
    ids=["1", "2", "3"] # 自定义 ID 列表，用于唯一标识每条记录
)

# 查询数据
# where_document={"$contains": "by"} 条件：documents中包含by的
aa = cll.get(ids=['1'], include=['embeddings'], where_document={"$contains": "by"})
print(aa)
print("-----"*20)
# 删除数据
# cll.delete(ids=['1'])
# print(cll.get())
# print("-----"*20)
# # 修改数据
cll.update(
    documents=["Article 12323456", "Article by fghjfghj;lk", "Article by Jill"],  # 文本内容列表，每个元素是一段文本（如文章、句子等）
    embeddings=[[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # 嵌入向量列表，每个元素是一个与 documents 对应的向量表示
    ids=["1", "2", "3"]  # 自定义 ID 列表，用于唯一标识每条记录
)
print(cll.get())





