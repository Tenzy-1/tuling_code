import os

from langchain_classic import hub
from langchain_classic.agents import create_openai_functions_agent, AgentExecutor
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.tools import create_retriever_tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()
tavily_search = TavilySearch(
    tavily_api_key=os.getenv("TAVILY_API_KEY")
)
# result = tavily_search.invoke("目前市场上苹果手机16的售价是多少？")
# print(result)
# print("-----"*35)

# 导入网页文档
loader = WebBaseLoader("https://news.qq.com/rain/a/20240920A07Y5Y00")
pages = loader.load()
print(pages)
print("-----"*35)

# 分割文档
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50,
    length_function=len
)

# 数据清洗
documents = text_splitter.create_documents([page.page_content.replace("\n","").replace(" ","") for page in pages if pages])
print(documents)
print("-----"*35)

# 词向量模型
embed_model = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),model="text-embedding-v2")

# # 存储到向量数据库
# db = Chroma.from_documents(documents,embed_model)
# # 查询
# query = "目前市场上苹果手机16的售价是多少？"
# # 查找相似内容
# results = db.similarity_search(query)
# for result in results:
#     print(result)

# 向量化
vector = FAISS.from_documents(documents,embed_model)
retriever = vector.as_retriever()

# # 查找相似内容
# results = retriever.invoke("目前市场上苹果手机16的售价是多少？")
# for result in results:
#     print(result)

# 创建文档检索工具
retriever_tool = create_retriever_tool(
    retriever, # 检索器
    "iPhone_price_search", # 检索工具的名称
    "搜索有关 iPhone 16 的价格信息。对于iPhone 16的任何问题，您必须使用此工具！" # 对于检索工具的描述
)

# 创建将在下游使用的工具列表
tools = [tavily_search,retriever_tool]

# 创建提示此模板
prompt = hub.pull("hwchase17/openai-functions-agent")

# 载入模型
llm = ChatOpenAI(
    model = "qwen-plus",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = os.getenv("DASHSCOPE_BASE_URL")
)

"""
    AgentExecutor:相当于agent的一个命令提示版
"""
# 构建OpenAI函数代理（agent）
agent = create_openai_functions_agent(llm=llm,tools=tools,prompt=prompt)

# 将代理与AgentExecutor工具结合起来,不添加handle_parsing_errors=True会报错
agent_executor = AgentExecutor(agent=agent,tools=tools,verbos=True,handle_parsing_errors=True)

# 执行代理
result = agent_executor.invoke({"input": "目前市场上苹果手机16的各个型号的售价是多少？如果我在此基础上加价5%卖出，应该如何定价?"})
print(result)
