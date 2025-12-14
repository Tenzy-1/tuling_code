from llama_index.core import Document
from llama_index.core.node_parser import SentenceWindowNodeParser

# 实例文档
document = Document(text="这是一个句子，这是第二个句子，这是第三个句子，这是第四个句子")

# 创建句子节点解析器
node_parser = SentenceWindowNodeParser(
    window_size=1, # 窗口大小，即每一个节点包含的句子数量
    window_metadata_key = "window",
    original_text_meta_key="original_text"
)

# 从文档中获取方法
nodes = node_parser.get_nodes_from_documents([document])
# 打印生成的节点
for node in nodes:
    print(node.text,node.metadata,"\n\n")

