from llama_index.core.prompts import RichPromptTemplate

context_str = """
    DeepSeek，全称杭州深度求索人工智能基础技术研究有限公司 [40]。DeepSeek是一家创新型科技公司 [3]，成立于2023年7月17日 [40]，使用数据蒸馏技术 [41]，得到更为精练、有用的数据 [41]。
    由知名私募巨头幻方量化孕育而生 [3]，专注于开发先进的大语言模型（LLM）和相关技术 [40]。注册地址 [6]：浙江省杭州市拱墅区环城北路169号汇金国际大厦西1幢1201室 [6]。法定代表人为裴湉 [6]，
    经营范围包括技术服务、技术开发、软件开发等 [6]。
"""
question = 'deepseek成立于哪一年？'

# 创建提示词模版
prompt_template = RichPromptTemplate(
    """
     根据我们提供的以下的上下文信息 {{ context_str }}，
     ----------------------------------------------------------------
     请回答下列问题：{{ query_str }}
    """
)

# 格式化为字符串（使用context_str和question替换模版中的context_str和query_str）
prompt_str = prompt_template.format(context_str=context_str, query_str=question)
print(prompt_str)

# 格式化聊天信息列表
prompt_messages = prompt_template.format_messages(context_str=context_str, query_str=question)
print(prompt_messages)

