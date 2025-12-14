# # 创建提示词
# from flask.cli import load_dotenv
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI
# import os
# load_dotenv()
#
# # 创建提示词模板
# prompt = ChatPromptTemplate.from_template("tell me a short joke about {topic}")
#
# # 创建llm模型
# model = ChatOpenAI(api_key = os.getenv("DASHSCOPE_API_KEY"),
#                    temperature=0,
#                    base_url= "https://dashscope.aliyuncs.com/compatible-mode/v1",
#                    model='qwen-plus')
#
# # 创建输出解释器
# output_parser = StrOutputParser()
#
# # 使用langchain链链接在一起
# # 使用"|"进行拼接，谁先执行，谁放在前面。实现的方法runnable
# chain = prompt|model|output_parser
#
# # 调用链：用户调用链之后使用invoke进行数据输入，把对应的数据进行替换，把得到的数据给到模型，
# # 对模型进行提问，得到回答，将得到的回答给输出解析器
# print(chain.invoke({"topic": "ice cream"}))

from flask.cli import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
load_dotenv()
import os
template= ChatPromptTemplate.from_template(
    "请讲一个关于{topic}的笑话，并以JSON格式返回。"
    "笑话主题：{topic}")

llm = ChatOpenAI(model="qwen-plus",
                 api_key=os.getenv("DASHSCOPE_API_KEY"),
                 base_url=os.getenv("DASHSCOPE_BASE_URL"))

output = JsonOutputParser()

chain = template | llm | output

responses = chain.invoke({"topic":"monkey"})
print(responses)
