
from llama_index.core.workflow import (
    Event,
    Workflow,
    StartEvent,
    StopEvent,
    step,
    Context,
)

from llama_index.utils.workflow import (
    draw_all_possible_flows,
    draw_most_recent_execution
)

from util import load_model

class JokeEvent(Event):
    """
        定义工作流事件：事件是用户定义的pydantic对象。您可以控制其属性和任何其它辅助的方法
    """
    joke:str

class JokeFlow(Workflow):
    def __init__(self,llm,**kargs):
        self.llm = llm
        super().__init__(**kargs)

    @step
    async def generate_joke(self,ctx:Context,ev:StartEvent) -> JokeEvent:
        topic = ev.topic
        prompt = f"生成一个标题是{topic}的故事"
        response = await self.llm.acomplete(prompt)
        # 存储一个k-v形式的数据
        await ctx.set("response",response)
        return JokeEvent(joke=str(response))

    @step
    async def print_joke(self,ev:JokeEvent,ctx:Context) -> StopEvent:
        joke = ev.joke
        print(await ctx.get("response"))
        prompt = f"对下面的故事进行分析：{joke}"
        response = await self.llm.acomplete(prompt)
        return StopEvent(result=str(response))

async def main():
    # 加载大模型
    llm,embed_model = load_model.get_llm()
    w = JokeFlow(llm=llm,timeout=60,verbose=False)
    result = await w.run(topic="小红帽")
    print(str(result))
    draw_all_possible_flows(w,filename="joke_flow_all.html")
    draw_most_recent_execution(w,filename="joke_flow_most.html")

import asyncio
asyncio.run(main())