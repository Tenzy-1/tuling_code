from llama_index.core.workflow import (
    Workflow,StartEvent,StopEvent,step,Event
)
import random

class FirstEvent(Event):
    first_output:str

class SecondEvent(Event):
    second_output:str

class LoopEvent(Event):
    loop_output:str

class MyWorkflow(Workflow):

    @step
    async def step_one(self,ev:StartEvent | LoopEvent):
        if random.randint(0,1) == 0:
            print("坏事发生了")
            return LoopEvent(loop_output="回答第一步")
        else:
            print("今天发生了什么好事")
            return FirstEvent(result="第一步完成")

    @step
    async def step_two(self,ev:FirstEvent) -> SecondEvent:
        print(ev.first_output)
        return SecondEvent(second_output="第二步完成")
    @step
    async def step_three(self,ev:SecondEvent) -> StopEvent:
        print(ev.second_output)
        return StopEvent(result="工作流结束")

    @step
    async def step_four(self,ev:LoopEvent) -> LoopEvent:
        print(ev.loop_output)
        return LoopEvent(loop_output="回答第一步")

    @step
    async def step_five(self,ev:LoopEvent) -> StopEvent:
        print(ev.second_output)
        return StopEvent(result="工作流结束")