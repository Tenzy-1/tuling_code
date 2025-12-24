import asyncio
from llama_index.core.agent.workflow import ReActAgent, FunctionAgent
from llama_index.llms import DeepSeek 
import os
from dotenv import load_dotenv

'''
    QWEN模型对llama index中的agent支持不好，所以采用DeepSeek
'''

# 加载 API 配置
load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")
api_base_url = os.getenv("DEEPSEEK_BASE_URL")

# 选择模型
model = "deepseek-chat"
llm = DeepSeek(model=model, api_key=api_key, api_base_url=api_base_url, temperature=0.1)

# 定义一个简单的计算器工具
def multiply(a: float, b: float) -> float:
    """两个数相乘并返回乘积"""
    return a * b


def add(a: float, b: float) -> float:
    """将两个数相加并返回和"""
    return a + b


workflow = FunctionAgent(
    tools=[multiply, add],
    llm=llm,
    system_prompt="你是一个可以使用工具执行基本数学运算的代理。请用中文回答",
)


# 将函数封装成 LlamaIndex 的工具
# 创建一个代理工作流，将计算器工具传入
# workflow = ReActAgent(
#     tools=[multiply, add],
#     llm=llm,
#     verbose=True,
#     system_prompt="""你是一个智能助手，可以调用工具来回答用户问题。
# 请严格按照以下格式作答：
#
# Question: 用户的问题
# Thought: 你的推理过程
# Action: 要调用的工具名称（如 multiply）
# Action Input: 参数（必须是 JSON 格式）
#
# 工具将返回 Observation: 结果
#
# 当你知道最终答案时，请使用：
# Final Answer: 答案内容
#
# 注意：结尾必须严格使用 Final Answer: 开头，不能用 Answer:。"""
# )


async def main():
    response = await workflow.run(user_msg="请计算20+(2*4)?")
    print("=== 最终响应 ===")
    print(response)

    # 运行代理
    # from llama_index.core.agent.workflow import AgentStream
    #
    # handler = workflow.run("请用中文计算：：20+(2*4)?", )
    #
    # async for ev in handler.stream_events():
    #     if isinstance(ev, AgentStream):
    #         print(f"{ev.delta}", end="", flush=True)
    #
    # response = await handler
    # print(response)

# 运行代理
if __name__ == "__main__":
    asyncio.run(main())