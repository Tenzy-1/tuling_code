"""
    这个知识点的核心逻辑是为了解决「固定模板无法适配动态、不规范原始数据」的问题，
    整体遵循「先预设规则→搭建骨架→关联规则与骨架→提供原料→自动加工填充」的闭环逻辑：
    首先，根据业务需求提前预设好一套或多套数据处理规则（比如数据脱敏、格式整理、内容过滤、动态计算等），
        这些规则是可复用的，能对杂乱的原始数据进行标准化加工；
    接着，搭建提示模板的固定骨架，明确提示词的整体结构、文案逻辑，
        并在需要填充数据的位置预留专属标识（即占位符），不填入任何固定内容；然后，通过关键的「关联绑定」步骤，
        将模板骨架中的占位符与预设的处理规则一一对应，相当于给模板下达指令「某个占位符位置，需要用某一套处理规则来生成对应的有效数据」；
    之后，收集业务场景中实际产生的未处理原始数据（如用户输入、上下文信息、业务台账等），作为处理规则的输入原料；
    最后，当需要生成完整提示词时，会自动触发之前的绑定关系，将原始数据传入对应处理规则中完成标准化加工，
    再把加工后的合规数据自动填充到模板的对应占位符中，最终形成一份结构规整、数据合规且符合业务需求的完整提示词，
    而整个逻辑的核心优势在于，无需反复修改模板骨架，仅需调整处理规则或替换原始数据，就能适配不同业务场景，
    既提升了模板的复用性，又保证了输出提示词的规范性与灵活性。
"""

from llama_index.core.prompts import RichPromptTemplate
import re

from ulid import R

context_str = """
    姓名：初见

    电话号码：13800138000

    身份证：123456798123456

    这项工作中，我们开发并发布了 Llama 2，这是一组经过预训练和微调的大型语言模型 (LLM)，其规模从 70 亿到 700 亿个参数不等。

    我们经过微调的 LLM 称为 Llama 2-Chat，针对对话用例进行了优化。

    在我们测试的大多数基准测试中，我们的模型都优于开源聊天模型，并且根据我们对有用性和安全性的人工评估，它们可能是闭源模型的合适替代品。
    
    """

qa_prompt_tmpl_str = """
    上下文信息如下：
    -------------
    {{context_str}}
    -------------
    给定上下文信息而不是先验知识，回答查询
    查询： {{query_str}}
    答案：
"""

def hidden_sentitive_info(text: str) -> str:
    """简单的脱敏函数示例，将文本中的数字替换为星号"""

    # 隐藏姓名，这里假设格式为姓名：Xxx
    text = re.sub(r'姓名：[^\n\r]+', '姓名：XXX', text)

    # 隐藏电话号码，假设为11位数字
    text = re.sub(r'电话号码：\b\d{11}\b', '电话号码：***********', text)

    # 隐藏身份证号码，15位或者18位、数字或字母X结尾
    text = re.sub(r'身份证：\d{15}(\d{2}[0-9Xx])?', '身份证：******************', text)

    return text


def format_context_fn(**kwargs):
    context_str = kwargs["context_str"]
    context_str = hidden_sentitive_info(context_str)

    # 使用项目符号格式化上下文
    context_list = context_str.strip().split("\n\n")
    context_list = [c.strip() for c in context_list if c.strip()]

    formatted_context = "\n\n".join([f"- {c}" for c in context_list])
    return formatted_context

prompt_tmpl = RichPromptTemplate(
    qa_prompt_tmpl_str,function_mappings ={"context_str":format_context_fn}
)

fmt_prompt = prompt_tmpl.format(
    context_str=context_str,
    query_str="Llama2的参数是多少？"
)

print("=== 格式化后的提示词 ===")
print(fmt_prompt)




# from llama_index.core.prompts import RichPromptTemplate
# import re

# qa_prompt_tmpl_str = """
# 上下文信息如下。
# --------------------- 
# {{ context_str }} 
# ---------------------
# 给定上下文信息而不是先验知识，回答查询。
# 查询：{{ query_str }}
# 答案：
# """


# def hide_sensitive_info(text):
#     """隐藏文本中的敏感信息"""
#     # 隐藏姓名（假设格式为 "姓名：XXX"）
#     text = re.sub(r'姓名：[^\n\r]+', '姓名：[已隐藏]', text)

#     # 隐藏身份证号码（15位或18位数字）
#     text = re.sub(r'身份证：\d{15}(\d{2}[0-9Xx])?', '身份证：[已隐藏]', text)

#     # 也可以隐藏其他格式的身份证
#     text = re.sub(r'身份证[：:]\s*\d+[0-9Xx]*', '身份证：[已隐藏]', text)

#     return text


# def format_context_fn(**kwargs):
#     # 用项目符号格式化上下文
#     context_str = kwargs["context_str"]
#     # 隐藏敏感信息
#     context_str = hide_sensitive_info(context_str)

#     # 用项目符号格式化上下文
#     context_list = context_str.split("\n\n")
#     context_list = [c.strip() for c in context_list if c.strip()]  # 修复原代码的bug

#     fmtted_context = "\n\n".join([f"- {c}" for c in context_list])
#     return fmtted_context


# prompt_tmpl = RichPromptTemplate(
#     qa_prompt_tmpl_str, function_mappings={"context_str": format_context_fn}
# )

# context_str = """\
# 姓名：初见

# 身份证：123456798123456

# 这项工作中，我们开发并发布了 Llama 2，这是一组经过预训练和微调的大型语言模型 (LLM)，其规模从 70 亿到 700 亿个参数不等。

# 我们经过微调的 LLM 称为 Llama 2-Chat，针对对话用例进行了优化。

# 在我们测试的大多数基准测试中，我们的模型都优于开源聊天模型，并且根据我们对有用性和安全性的人工评估，它们可能是闭源模型的合适替代品。
# """

# fmt_prompt = prompt_tmpl.format(
#     context_str=context_str, query_str="llama2有多少参数？"
# )
# print(fmt_prompt)