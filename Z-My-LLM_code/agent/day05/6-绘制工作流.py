from llama_index.core.workflow import (
    Event,
    StartEvent,
    StopEvent,
    Workflow,
    step,
)
from llama_index.utils.workflow import (
    draw_all_possible_flows,
    draw_most_recent_execution,
)
from util import load_model

class JokeEvent(Event):
    """
    Joke:str定义工作流事件：事件是由用户pydantic对像，你可以控制其属性和其它任何辅助方法
    """
    joke:str

class JokeFlow(Workflow):
    """
    设置工作流类，工作流通过子类集成Workflow
    """

    def __init__(self,llm,**kwargs):
        super().__init__(**kwargs)
        self.llm = llm

    @step
    async def generate_joke(self,ev:StartEvent) -> JokeEvent:
        """
        工作流入口：StartEvent：表示向何处发送初始工作流输入
            它可以保存任意属性，这里我们是用来访问上题的ev.topic，如果不存在该属性会引发错误，
            也可以通过使用ev.get('topic')，来处理属性可能不存在的情况，而不会引发错误
            -> JokeEvent函数的返回值必须要写
        """
        topic = ev.topic
        prompt = f"请生成一个关于{topic}的小故事，大约100字左右"
        response = await self.llm.acomplete(prompt)
        return JokeEvent(joke=str(response))

    @step
    async def critique_joke(self,ev:JokeEvent) -> StopEvent:
        """
        工作流出口：StopEvent：表示工作流何时结束
        """
        joke = ev.joke
        print("LLM大模型生成故事")
        print(joke)

        prompt = f"对下面的故事进行分析：{joke}"
        response = await self.llm.acomplete(prompt)
        return StopEvent(result=str(response))

async def mian():
    # 加载大模型和嵌入模型
    llm,embed_model = load_model.get_llm()
    w = JokeFlow(llm,timeout=60,verbose=False)
    result = await w.run(topic="小红帽")
    print(str(result))
    # 绘制工作流方法1：展示当前 工作流 中所有可能的执行路径（包括条件分支）
    draw_all_possible_flows(w, filename="joke_flow_all.html")
    # 绘制工作流方法2：展示最近一次 工作流 执行时的实际路径（只包含这次走过的步骤）
    draw_most_recent_execution(w, filename="joke_flow_most.html")

import asyncio

asyncio.run(mian())