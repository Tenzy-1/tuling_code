from llama_index.core.workflow import InputRequiredEvent,HumanResponseEvent
from llama_index.core.workflow import step,StopEvent,StartEvent,Workflow
import asyncio

class HumanInTheLoopWorkflow(Workflow):
    @step
    async def step1(self,ev:StartEvent) -> InputRequiredEvent:
        # 提示用户输入预算信息
        return InputRequiredEvent(prefix="请输入您的预算信息：")
    @step
    async def step2(self,ev:HumanResponseEvent) -> StopEvent:
        # 在这里接收到人类输入的信息并进行处理
        res = ev.response
        return StopEvent(result=f"根据你的预算：{res},即将为你生成一个规划")

async def main():
    handler = HumanInTheLoopWorkflow().run()

    # 获取一个工作流处理器，就是一个异步生成器，通过迭代这个生成器，可以实时的捕获工作流的执行状态
    async for event in handler.stream_events():
        # 如果获取的是InputRequiredEvent对象，那么就可以让人类进行输入
        # isinstance(event,InputRequiredEvent) 判断 event 是不是 InputRequiredEvent 的对象
        if isinstance(event,InputRequiredEvent):
            # 获取人类的问题
            response = input(event.prefix)
            # 将人类的回答包装成HumanResponseEvent对象，然后发送给工作流
            handler.ctx.send_event(HumanResponseEvent(response=response))

    final_result = await handler
    print(final_result)

if __name__ == "__main__":
    asyncio.run(main())