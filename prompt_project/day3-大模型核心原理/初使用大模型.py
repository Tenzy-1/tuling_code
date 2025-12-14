from openai import OpenAI
from dotenv import load_dotenv
import os
# https://bailian.console.aliyun.com/#/home
load_dotenv()  # 从我们的env文件中加载出对应的环境变量

client = OpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"), base_url=os.getenv("DASHSCOPE_BASE_URL"))
models = client.models.list()
print(models.data)
for i in models.data:
    print(i.id)



