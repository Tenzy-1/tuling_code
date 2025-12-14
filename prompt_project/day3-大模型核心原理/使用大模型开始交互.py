from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # 从我们的env文件中加载出对应的环境变量

client = OpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"), base_url=os.getenv("DASHSCOPE_BASE_URL"))
user_prompt = input('请输入你的问题：')
response = client.chat.completions.create(
    model="qwen-plus",
    messages=[{
        'role': 'system',
        'content': '我是你的助手，我的名字叫tom，我能够帮助您解决各种各样的问题!'},

        {'role': 'user',
         'content': user_prompt}
    ],
)
print(response.choices[0].message.content)
