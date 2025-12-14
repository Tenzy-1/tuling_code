from llama_index.core.node_parser import HTMLNodeParser
from llama_index.readers.file import FlatReader
from pathlib import Path

# 读取文件
html_docs = FlatReader().load_data(Path("data/index.html"))

# 需要使用HTMLNodeParser，指定根据哪些标签创建节点
# 需要安装 pip install beautifulsoup4
parser = HTMLNodeParser(tags = ["title","p","h1","li","div"])
nodes = parser.get_nodes_from_documents(html_docs)
print(nodes)