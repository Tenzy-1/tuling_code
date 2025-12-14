# from langchain_core.output_parsers import JsonOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# prompt = ChatPromptTemplate.from_messages([
#     ("system","你是一个智能医疗助手"),
#     ("user","{input}")
# ])
#
# llm = ChatOpenAI(model="qwen-plus",
#                  api_key=os.getenv("DASHSCOPE_API_KEY"),
#                  base_url=os.getenv("DASHSCOPE_BASE_URL"))
#
# output = JsonOutputParser()
#
# chain = prompt | llm | output
#
# # 如果要用JSON格式输出，问题里面要进行提示
# res = chain.invoke({"input":"什么是癌症的钙化？使用JSON格式输出"})
# print(res)
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.chains import create_retrieval_chain
from dotenv import load_dotenv
from save_embedding import faiss_conn
import os

load_dotenv()

prompt = ChatPromptTemplate.from_template(
    """
    仅根据提供的上下文回答以下问题:
    <context>
    {context}
    </context>
    
    问题:{input}
    """
)

llm = ChatOpenAI(
    model="qwen-plus",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = os.getenv("DASHSCOPE_BASE_URL"),
)

# 文档组合链
document_chain = create_stuff_documents_chain(llm,prompt)
# 创建检索器
retriever = faiss_conn().as_retriever()
# 检索前三条数据
retriever.search_kwargs = {"k":3}
# 检索链
# retriever和document_chain 位置不能反
#先从知识库中筛选出与问题相关的文档片段,再基于检索到的文档内容，结合问题生成最终回答
retrieval_chain = create_retrieval_chain(retriever,document_chain)

response = retrieval_chain.invoke({"input":"最最重要的信息是哪一条？"})
print(response["answer"])







