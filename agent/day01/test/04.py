import asyncio

from llama_index.core.workflow import step,Workflow,StartEvent,StopEvent


class MyWorkflow(Workflow):

    @step
    async def my_step(self,ev:StartEvent) -> StopEvent:
        return StopEvent(result="hello world")


async def main():
    w = MyWorkflow(timeout=10,verbose=True)
    result = await w.run()
    print(result)

if __name__ == '__main__':
    asyncio.run(main())
