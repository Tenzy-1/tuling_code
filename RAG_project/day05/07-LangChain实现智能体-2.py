import os
from dotenv import load_dotenv
from langchain_classic.agents import AgentExecutor, create_openai_functions_agent
from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
load_dotenv()

tavily_search = TavilySearch(tavily_api_key=os.getenv("TAVILY_API_KEY"))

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

llm = ChatOpenAI(model="qwen-plus",
                 api_key=os.getenv("DASHSCOPE_API_KEY"),
                 base_url=os.getenv("DASHSCOPE_BASE_URL"),
                 temperature=0)

prompt= ChatPromptTemplate([
    # 系统
    SystemMessage(content="你是一个客服助手，使用工具回答问题。传递给工具的内容必须是准确的json数据不结尾的括号多加一个,如果是字符串数据必须和输入的保持一致要完整,不是篡改**重要规则**,"),
    # 用户
    ("user","{input}"),
    # 关键点：添加代理中间步骤占位符
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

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

# 创建智能体
agent = create_openai_functions_agent(llm=llm,tools=tools,prompt=prompt)
agent_executor = AgentExecutor(agent=agent,tools=tools,verbos=True,handle_parsing_errors=True)

# 定义一些测试询问
queries = [
    "请问订单1024的状态是什么？",
    "请问tom公司退款政策是什么？",
    "2024年谁胜出了美国总统的选举"
]

for query in queries:
    result = agent_executor.invoke({"input":query})
    print("结果",result)