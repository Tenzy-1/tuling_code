# from langchain import hub
# from langchain.agents import create_openai_functions_agent, AgentExecutor
# from langchain_core.tools import create_retriever_tool
# from langchain_openai import ChatOpenAI
# from aa向量存储 import faiss_conn
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# # 构成：
#     # 1.检索器
#     # 2.工具（封装检索器）
#     # 3.提示词
#     # 4.模型
#     # 5.智能体（agent）
#
# retriever = faiss_conn().as_retriever()
# print(retriever)
#
# retriever_tool  = create_retriever_tool(
#      retriever,
#     "重要事情区分检索器",
#     "要区分搜索网页中重要的事情，您就必须要使用此工具。"
# )
#
# tools = [retriever_tool]
#
# # 提示词
# prompt =  hub.pull("hwchase17/openai-functions-agent")
#
# llm = ChatOpenAI(
#     model="qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# # 创建agent
# agent = create_openai_functions_agent(llm,tools,prompt)
#
# # verbose=True：详细模式
# agent_data = AgentExecutor(agent=agent,tools=tools,verbose=True)
# res = agent_data.invoke({"input":"以上所有的事情介绍条目中哪一条最重要？"})
# print(res)
from PyQt5.QtGui import qPixelFormatYuv
# from langchain_openai import ChatOpenAI
# from langchain.prompts import PromptTemplate
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# llm = ChatOpenAI(
#     model="qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# prompt = PromptTemplate(template="请对{text}做一个分析")
#
# input = prompt.format(text="python")
#
# response = llm.invoke(input)
#
# print(response)


# from langchain_openai import ChatOpenAI
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# system_template = "你是一个只能翻译官请将 {language_1} 翻译成 {language_2}"
# human_template = "{text}"
#
# chat_prompt = ChatPromptTemplate([
#     ("system", system_template),
#     ("human", human_template),
# ])
#
# llm = ChatOpenAI(
#     model="qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# # input = chat_prompt.format_messages(language_1 = "英文",
# #                             language_2 = "中文",
# #                             text = "I love large language model")
#
# input = chat_prompt.format_prompt(language_1 = "英文",
#                             language_2 = "中文",
#                             text = "I love large language model").to_messages()
#
# response = llm.invoke(input)
# print(response)

# from langchain_openai import ChatOpenAI
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# system_template = "你是一个只能翻译官请将 {language_1} 翻译成 {language_2}"
# systemTemplate = SystemMessagePromptTemplate.from_template(system_template)
# human_template = "{text}"
# humanTemplate = HumanMessagePromptTemplate.from_template(human_template)
# chat_template = ChatPromptTemplate.from_messages([systemTemplate, humanTemplate])
# input = chat_template.format_messages(language_2 = "中文",
#                               language_1 = "英文",
#                               text = "I love twl")
#
# llm = ChatOpenAI(
#     model="qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# response = llm.invoke(input)
# print(response)

# import os
# from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# load_dotenv()
#
# examples = [
#     {"input": "2+2", "output": "4", "description": "加法运算"},
#     {"input": "5-2", "output": "3", "description": "减法运算"},
# ]
#
# prompt_template = "你是一个数学专家，输入算式{input}，结果是{output}"
# prompt_example = PromptTemplate.from_template(prompt_template)
#
# prompt = FewShotPromptTemplate(
#     examples = examples,
#     example_prompt = prompt_example,
#     suffix = "你是一个数学专家，输入算式{input}，结果是{output}",
#     input_variables=["input", "output"],
# )
#
# input = prompt.format(input="2*2",output="4")
#
# llm = ChatOpenAI(
#     model="qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# response = llm.invoke(input)
# print(response)



# from langchain_community.chat_models import ChatTongyi
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# llm = ChatTongyi(api_key=os.getenv("DASHSCOPE_API_KEY"),
#            base_uri=os.getenv("DASHSCOPE_BASE_URL"),
#            model="deepseek-v3")
#
# text = "我真的好想（将此句话补充完整）"
# res = llm.invoke(text)
# print(res.content)



# from langchain_community.embeddings import DashScopeEmbeddings
# from dotenv import load_dotenv
# load_dotenv()
#
# embeddings = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),
#                     model = "text-embedding-v3")
#
# text1 = "大模型"
# text2 = "涂万理"
#
# question =  "涂万理会玩大模型吗？"
# doc_res = embeddings.embed_documents([text1])
# print(doc_res)
# print("---"*10)
# res = embeddings.embed_query(question)
# print(res)


# import os
# from langchain_core.output_parsers import JsonOutputParser, XMLOutputParser, StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# load_dotenv()
#
# system_template = "你是一个翻译助手"
#
# prompt = ChatPromptTemplate.from_messages([
#     ("system",system_template),
#     ("user","{input}")
# ])
#
# prompt_content =  prompt.format_messages(input="请将 you still have lots more to work on 翻译成中文，并按照JSON格式输出")
#
# llm = ChatOpenAI(
#     model = "qwen-plus",
#     api_key = os.getenv("DASHSCOPE_API_KEY"),
#     base_url = os.getenv("DASHSCOPE_BASE_URL"),
# )
#
# response = llm.invoke(prompt_content)
# output = JsonOutputParser()
# # output = XMLOutputParser()
# # output = StrOutputParser()
#
# # chain = prompt | llm | output
# # response = chain.invoke({"input":"请将 you still have lots more to work on 翻译成中文，并按照JSON格式输出"})
# print(response)


# # pdf文档进行处理
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
#
# pdf_document = PyPDFLoader("财务管理文档.pdf")
# pages = pdf_document.load_and_split()
#
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=200,
#     chunk_overlap=100,
#     length_function=len
# )
#
# responses = text_splitter.create_documents([page.page_content.replace("\n","").replace(" ","") for page in pages if pages])
# print(responses)


# 向量模型
# import os
# from langchain_community.embeddings import DashScopeEmbeddings
# from dotenv import load_dotenv
# load_dotenv()
#
# embedding_model = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY") ,model="text-embedding-v3")
# text_list = ["你好","How are you"]
# question = "你好吗？"
# res1 = embedding_model.embed_documents(text_list)
# # print(res1)
# print(len(res1),res1[0],res1[1])
# print("_____"*23)
#
# res2 = embedding_model.embed_query(question)
# print(res2)


# 向量存储
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_community.embeddings import DashScopeEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# import os
# from dotenv import load_dotenv
# load_dotenv()
#
# pdf_document = PyPDFLoader("财务管理文档.pdf")
# pages = pdf_document.load_and_split()
#
# split_document = RecursiveCharacterTextSplitter(
#     chunk_size=200,
#     chunk_overlap=100,
#     length_function=len,
#     add_start_index=True
# )
#
# paragraphs = split_document.create_documents([page.page_content.replace("\n","").replace(" ","") for page in pages if pages])
#
# embedding_model = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),model="text-embedding-v3")
#
# db = Chroma.from_documents(paragraphs,embedding_model)
#
# query = "会计核算基础规范"
#
# result = db.similarity_search(query)
# print(result)

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_community.embeddings import DashScopeEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# import os
# from dotenv import load_dotenv
# load_dotenv()
# pdf_document = PyPDFLoader("财务管理文档.pdf")
#
# pages = pdf_document.load_and_split()
#
# split_document = RecursiveCharacterTextSplitter(
#     chunk_size=200,
#     chunk_overlap=100,
#     length_function=len,
#     add_start_index=True
# )
#
# paragraphs =  split_document.create_documents([page.page_content.replace("\n","").replace(" ","") for page in pages if  pages])
#
# embedding_model = DashScopeEmbeddings(dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),model="text-embedding-v3")
#
# db = Chroma.from_documents(paragraphs, embedding_model)
#
# query = "会计计算核验准则"
# results = db.similarity_search(query)
# for result in results:
#     print(result.page_content)


# word文档和检索其
from langchain_community.document_loaders import UnstructuredWordDocumentLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from dotenv import load_dotenv
load_dotenv()

word_document = UnstructuredWordDocumentLoader("人事管理流程.docx")

pages = word_document.load_and_split()

split_document =  RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=100,
    length_function=len,
    add_start_index=True
)

paragraphs = split_document.create_documents([page.page_content.replace("\n","",).replace(" ","") for page in pages if pages])

embedding_model = DashScopeEmbeddings(
    dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="text-embedding-v3"
)

db = Chroma.from_documents(paragraphs,embedding_model)

retriever = db.as_retriever()

query = "试用和转正流程"

docs = retriever.get_relevant_documents(query)
for doc in docs:
    print(f"{doc.page_content}\n-------\n")