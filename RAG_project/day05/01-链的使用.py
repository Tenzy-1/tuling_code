from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

template = "桌子有{number}个苹果，四个核桃和3本书，一共有几个水果?"

# 原始字符串模板
prompt_temp = PromptTemplate.from_template(template)

# 根据模板创建提示
prompt = prompt_temp.format(number=2)

model = ChatOpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"),
                   base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1",
                   temperature=0,
                   model="qwen-plus")

# 传入提示：调用模型返回结果
result = model.invoke(prompt)
print(result)

