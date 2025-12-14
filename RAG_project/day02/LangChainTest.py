# import os
# from dotenv import load_dotenv
# from openai import base_url
# from pyexpat.errors import messages
#
# load_dotenv()
#
# llm = ChatOpenAI(
#     api_key= os.getenv('DASHSCOPE_API_KEY'),
#     base_url = os.getenv('DASHSCOPE_BASE_URL'),
#     model_name = "qwen-turbo"
# )
#
# messages = [
#     SystemMessage(content="你是一个人工智能学习助手，你叫小凯，主要回答AI领域和Java开发方面的问题"),
#     HumanMessage(content="我叫小王"),
#     SystemMessage(content="暂时无法获取天气"),
#     HumanMessage(content="小凯，能不能帮我获取一下今天的天气预报")
# ]
#
# # answer= llm.invoke("关于AI算法工程师的面试，你可以给出什么意见？")
# # print(answer) # 可以输出使用了多少token
# # print("-----"*35)
# # print(answer.content) # 只输出对话
#
# answer= llm.invoke(messages)
# print(answer) # 可以输出使用了多少token
# print("-----"*35)
# print(answer.content) # 只输出对话
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()

# 模型
llm = ChatOpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url=os.getenv('DASHSCOPE_BASE_URL'),
    model_name = "qwen-turbo"
)

# 模板
prompt = ChatPromptTemplate.from_messages([
    ("system","你是世界级技术文档编写者"),
    ("user","{input}")
])
print(prompt)

# 输出解析器格式
output_parser = JsonOutputParser()
chain = prompt | llm | output_parser
results = chain.invoke({"input":"请写一份中文版的AI算法工程师相关的技术文档，使用Json格式返回数据"})
print(results)
