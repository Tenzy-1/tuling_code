import os
from dotenv import load_dotenv
from langchain_classic.chains.llm_math.base import LLMMathChain

from langchain_openai import ChatOpenAI
load_dotenv()

llm =  ChatOpenAI(model="qwen-plus",
                  api_key=os.getenv("DASHSCOPE_API_KEY"),
                  base_url=os.getenv("DASHSCOPE_BASE_URL"))

llm_math = LLMMathChain.from_llm(llm)

res = llm_math.invoke("5 ** 3 + 100 / 2的结果是多少？")
print(res)