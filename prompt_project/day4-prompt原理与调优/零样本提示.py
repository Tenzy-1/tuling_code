from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"),
                base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")

# 情感分析
prompt = """
将文本分类为中性、负面或正面。
文本：我认为这家餐馆的菜品非常难吃。
情感：
"""


# 在上面的提示中，我们没有向模型提供任何示例——这就是零样本能力的作用。
def get_completion(prompt, model="qwen-plus"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,  # 模型输出的随机性，0 表示随机性最小
    )
    return response.choices[0].message.content


print(get_completion(prompt))