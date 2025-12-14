# 在线模型调用
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://huggingface.co/uer/gpt2-chinese-cluecorpussmall"
API_TOKEN = os.getenv("HF_TOKEN", "")
headers = {"Authorization": f"Bearer {API_TOKEN}"}

# 不使用token进行匿名访问
response = requests.post(API_URL, headers=headers, json={"inputs": "你好，HuggingFace！"})
print(response.json())