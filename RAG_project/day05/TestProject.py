from dotenv import load_dotenv
import os
from langchain_classic import hub
from langchain_classic.agents import create_openai_functions_agent, AgentExecutor
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import create_retriever_tool, Tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()
#
# tavily_search = TavilySearch(tavily_api_key=os.getenv("TAVILY_API_KEY"))
#
# loader = WebBaseLoader("https://news.qq.com/rain/a/20240920A07Y5Y00")
# pages = loader.load()
#
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=20,
#     length_function=len
# )
#
# paragraphs = text_splitter.create_documents([page.page_content.replace("\n","").replace(" ","") for page in pages if pages])
# embed_model = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),model="text-embedding-v2")
#
# vector = FAISS.from_documents(paragraphs,embed_model)
# retriever = vector.as_retriever()
#
# tool = create_retriever_tool(
#     retriever,
#     "iPhone_price_search",  # 检索工具的名称
#     "搜索有关 iPhone 16 的价格信息。对于iPhone 16的任何问题，您必须使用此工具！"  # 对于检索工具的米描述
# )
#
# tools = [tavily_search,tool]
#
# prompt = hub.pull("hwchase17/openai-functions-agent")
#
# llm = ChatOpenAI(
#     model = "qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL")
# )
#
# """
#     llm: BaseLanguageModel,
#     tools: Sequence[BaseTool],
#     prompt: ChatPromptTemplate,
# """
# agent = create_openai_functions_agent(
#     llm=llm,
#     tools=tools,
#     prompt=prompt,
# )
#
# agent_executor = AgentExecutor(agent=agent,tools=tools,werbo=True,handle_parsing_errors=True)
#
# results = agent_executor.invoke({"input":"目前市场上苹果手机16的各个型号的售价是多少？如果我在此基础上加价5%卖出，应该如何定价?"})
#
# print(results)

# 定义查询订单状态的函数
def query_order_status(order_id):
    if order_id == "1024":
        return "订单 1024 的状态是：已发货，预计送达时间是 3-5 个工作日。"
    else:
        return f"未找到订单 {order_id} 的信息，请检查订单号是否正确。"

# 定义退款政策说明函数
def company_refund_policy(company_name):
    print(company_name)
    if company_name == "tom公司":
        return "tom公司的退款政策是：在购买后7天内可以申请全额退款，需提供购买凭证。"
    else:
        print('输入有误')

# 查询年龄
def get_age(name):
    if name == "tom":
        print(name)
        return "我的年龄是56岁！"
    else:
        print('输入有误')

tavily_search = TavilySearch(tavily_api_key=os.getenv("TAVILY_API_KEY"))

# 初始化工具
tools = [
    tavily_search,
    Tool(
        name="query_order_status",
        func=query_order_status,
        description="根据订单ID查询订单状态",
        args={"order_id":"订单的ID"}
    ),
    Tool(
        name="company_refund_policy",
        func=company_refund_policy,
        description="查询某某公司退款政策详细内容",
        args={"company_name":"公司名称"}
    ),
    Tool(
        name="get_age",
        func=get_age,
        description="查询tom年龄大小",
        args = {"name":"名字"}
    )
]

prompt = ChatPromptTemplate([
    SystemMessage(content="你是一个客服助手，使用工具回答问题。传递给工具的内容必须是准确的json数据不结尾的括号多加一个,如果是字符串数据必须和输入的保持一致要完整,不是篡改**重要规则**,"),
    ("user","{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad") # agent占位符
])

llm = ChatOpenAI(
    model="qwen-plus",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = os.getenv("DASHSCOPE_BASE_URL"),
)

agent = create_openai_functions_agent(prompt=prompt,llm=llm,tools=tools)

agent_executor = AgentExecutor(agent=agent, tools=tools,verbose=True,handle_parsing_errors=True)

queries = [
    "请问订单1024的状态是什么？",
    "请问tom公司退款政策是什么？",
    "2024年谁胜出了美国总统的选举"
]
for query in queries:
    print(query)
    result = agent_executor.invoke({"input":query})
    print(result)






