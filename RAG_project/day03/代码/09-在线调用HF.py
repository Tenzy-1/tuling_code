import os

from langchain_core.messages import HumanMessage
from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv
load_dotenv()

ENDPOINT_URL = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
# ENDPOINT_URL = "deepseek-ai/DeepSeek-R1"
HF_TOKEN = os.getenv('HF_TOKEN')

llm = ChatHuggingFace(
    endpoint_url=ENDPOINT_URL,
    temperature=0.01,
    huggingfacehub_api_token=HF_TOKEN
)

response = llm.invoke([HumanMessage(content="解释langchain是什么？")])
print(response.content)

