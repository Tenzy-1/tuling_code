from llama_index.core.prompts import RichPromptTemplate
from llama_index.core import ChatPromptTemplate
from llama_index.core.llms import ChatMessage, MessageRole


context_str = """
    DeepSeek，全称杭州深度求索人工智能基础技术研究有限公司 [40]。DeepSeek是一家创新型科技公司 [3]，成立于2023年7月17日 [40]，使用数据蒸馏技术 [41]，得到更为精练、有用的数据 [41]。
    由知名私募巨头幻方量化孕育而生 [3]，专注于开发先进的大语言模型（LLM）和相关技术 [40]。注册地址 [6]：浙江省杭州市拱墅区环城北路169号汇金国际大厦西1幢1201室 [6]。法定代表人为裴湉 [6]，
    经营范围包括技术服务、技术开发、软件开发等 [6]。
"""
question = 'deepseek成立于哪一年？'

prompt_template = RichPromptTemplate(
    "我们给出一下上下文信息："
    "{{ context_str }}"
    "----------------------------------------------------------------"
    "请回答下列问题："
    "{{ query_str }}"
)

str = prompt_template.format(context_str=context_str, query_str=question)
print(str)

message = prompt_template.format_messages(context_str=context_str, query_str=question)
print(message)
"-------------------------------------------------------------------------------------------"
template = [
    ChatMessage(role=MessageRole.SYSTEM, content="你是一个知识渊博的助手。"),
    ChatMessage(role=MessageRole.USER, content="帮我生成一个关于{topic}的故事")
]

chat_template = ChatPromptTemplate(message_templates=template)

story_mimi = chat_template.format(topic="猫咪")
print(story_mimi)

story_row = chat_template.format_messages(topic="牛")
print(story_row)