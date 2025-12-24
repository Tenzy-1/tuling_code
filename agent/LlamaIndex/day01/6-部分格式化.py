from llama_index.core.prompts import RichPromptTemplate
from streamlit import context

"""
    只有当所有的占位符都被填充后，才能生成最终的提示词内容。
    如果只想预设部分占位符的值，可以使用 partial_format 方法，（但是输出的时候不会自动填充）
"""
qa_prompt_template_str = """
    上下文信息如下。
    ---------------------
    {{ context_str }}
    ---------------------
    给定上下文信息而不是先验知识，回答查询。
    请以 {{ tone_name }} 的格式写出答案
    查询: {{ query_str }}
    答案: 
"""

# 可以将目前已有的变量内容先后填充到提示词模版中国，没有的变量可以稍后再进行填充（和langchain的区别是可以先进行一部分的变量填充）
prompt_template = RichPromptTemplate(qa_prompt_template_str)

prompt_template_1 = prompt_template.partial_format(tone_name="专业严谨的")

print("=== 部分格式化后的提示词模版 ===")
print(prompt_template_1)

prompt_template_final = prompt_template_1.format(
    context_str="Llama2是Meta公司发布的大型语言模型，具有强大的自然语言处理能力。",
    query_str="Llama2的参数是多少？"
)

print("=== 最终格式化后的提示词 ===")
print(prompt_template_final)


prompt_template_meaaages_final = prompt_template_1.format_messages(
    context_str="Llama2是Meta公司发布的大型语言模型，具有强大的自然语言处理能力。",
    query_str="Llama2的参数是多少？"
)

print("=== 最终格式化后的提示词(chat_messages格式) ===")
print(prompt_template_meaaages_final)