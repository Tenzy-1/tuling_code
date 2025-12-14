from llama_index.core.node_parser import MarkdownNodeParser
from llama_index.readers.file import FlatReader
from pathlib import Path

# 读取文档
md_docs = FlatReader().load_data(Path("data/readme.md"))
# 需要使用MarkdownNodeParser，指定根据哪些标签创建节点
parser = MarkdownNodeParser()
nodes = parser.get_nodes_from_documents(md_docs)
print(nodes)