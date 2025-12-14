from llama_index.core.workflow import (
    Event,
    StartEvent,
    StopEvent,
    Workflow,
    step,
)
from util import load_model

class JokeEvent(Event):
    """
       定义工作流事件：事件是用户的pydantic对象。你可以控制其属性和其它任何辅助方法
    """
    joke:str

class JokeFlow(Workflow):
    """ 设置工作流类 ，工作流通过子类集成Workflow"""

    def __init__(self, llm, **kwargs):
        super().__init__(**kwargs)
        self.llm = llm

    @step
    async def generate_joke(self,ev:StartEvent)->JokeEvent:
        """
        工作流入口：
        StartEvent：表示向何处发送初始工作流输入
            它可以保存任意属性，这里我们是用来访问上题的 ev.topic，如果不存在该属性，则会引发错误，
            您也可以通过使用ev.get("topic")，来处理属性可能不存在的情况，而不会引发错误
            -> JokeEvent函数的返回必须要写
        :param ev:
        :return:
        """
        topic = ev.topic
        prompt = f"请生成一个关于{topic}的小故事，大约100字左右"
        response = await self.llm.acomplete(prompt)
        return JokeEvent(joke=str(response))

    @step
    async def critique_joke(self,ev:JokeEvent)->StopEvent:
        """
            工作流出口点：当工作流遇见StopEvent，他会立刻停止并返回内容
        :param ev:
        :return:
        """
        joke = ev.joke
        print("LLM大模型生成的故事")
        print(joke)

        prompt = f"对下面的故事进行分析：{joke}"
        response = await self.llm.acomplete(prompt)
        return StopEvent(result=str(response))

async def main():
    # 加载大模型和嵌入模型
    llm,embed_model = load_model.get_llm()
    w = JokeFlow(llm,timeout=60,verbose=False)
    result = await w.run(topic="小红帽")
    print(str(result))

import asyncio

# 因为w.run()是一个异步函数，所以我们需要使用asyncio.run()来运行它
asyncio.run(main())
