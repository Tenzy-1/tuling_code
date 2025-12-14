# from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# import os
# load_dotenv()
# # 原始字符串模板
# template = "桌子上有{number}个苹果，四个桃子和三本书，一共有几个水果?"
#
# # 创建模型实例
# llm = ChatOpenAI(temperature=0,
#                  base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1",
#                  openai_api_key=os.getenv("DASHSCOPE_API_KEY"),
#                  model="qwen-plus")
#
# # 创建LLMChain实例
# # 将数据信息（大模型和提示词）进行融合
# llm_chain = LLMChain(llm=llm, # 大模型
#                      prompt=PromptTemplate.from_template(template=template) # 提示词
#                      )
#
#
# # 调用LLMChain实例，返回结果
# result = llm_chain.invoke({'number':2})
# print(type(result))
# print(result['text'])


# from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# import os
# load_dotenv()
# template = PromptTemplate(
#     input_variables = ["role","fruit"],
#     template = "{role}喜欢吃{fruit}?"
# )
#
# llm = ChatOpenAI(
#     api_key=os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
#     model = "qwen-plus"
# )
#
# chain = template | llm
#
# input_list = [
#     {"role": "猪八戒", "fruit": "人参果"}, {"role": "孙悟空", "fruit": "仙桃"}
# ]
#
# responses = chain.batch(input_list)
#
# # for i in range(0,len(responses),1):
# #     print(responses[i].content)
#
# print(responses[0].content)
# print(responses[1].content)

import os

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI


template = PromptTemplate(
    input_variables=["role","fruit"],
    template="{role}喜欢吃{fruit}？"
)

llm = ChatOpenAI(model="qwen-plus",
           api_key=os.getenv("DASHBOARD_API_KEY"),
           base_url=os.getenv("DASHBOARD_BASE_URL"))

