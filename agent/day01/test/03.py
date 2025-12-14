import asyncio
from llama_index.core.agent import ReActAgent
from llama_index.core.tools import FunctionTool
from llama_index.llms.dashscope import DashScope
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = os.getenv("DASHSCOPE_BASE_URL")
model = DashScope(model="qwen-plus",api_key=api_key)

def add_function(a: float,b:float) -> float:
    return a+b

add_tool = FunctionTool.from_defaults(fn=add_function)

tools = [add_tool]

agent = ReActAgent.from_tools(
    tools=tools,
    llm=model,
    verbose=True,#用于控制程序是否输出详细的运行信息
)

async def chat():

    response = await agent.achat("2乘以2等于多少?")
    print(str(response))

if __name__ == '__main__':
    asyncio.run(chat())