# 导入和使用 WebBaseLoader
import os

os.environ['USER_AGENT']="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:144.0) Gecko/20100101 Firefox/144.0"

from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv
import bs4
# 对于嵌入模型，这里通过 API调用  阿里社区提供的向量模型库
from langchain_community.embeddings import DashScopeEmbeddings
# 使用此嵌入模型将文档摄取到矢量存储中
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
load_dotenv()

def faiss_conn():
    loader = WebBaseLoader(
        web_path="https://www.gov.cn/toutiao/",
        bs_kwargs=dict(parse_only=bs4.SoupStrainer(class_="infolist dot radius fz22"))
    )

    docs = loader.load()

    embeddings = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),model="text-embedding-v2")
    # print(embeddings)
    # 使用分割器分割文档
    text_splitter= RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    documents = text_splitter.split_documents(docs)
    # print(documents)

    # 向量存储，embeddings 会将 documents 中的每个文本片段转换为向量，并将这些这些向量存储在FAISS向量数据库中
    vector = FAISS.from_documents(documents[:10],embeddings)
    return vector


# faiss_conn()

