from llama_index.core.node_parser import HierarchicalNodeParser
from llama_index.core import SimpleDirectoryReader

documents = SimpleDirectoryReader(input_files=['data/小说.txt']).load_data()

parser = HierarchicalNodeParser.from_defaults(
    chunk_sizes = [2048,512,128]
)

nodes = parser.get_nodes_from_documents(documents)

# 文档转换成节点
for node in nodes:
    print(f"ID:{node.node_id},Text:{node.text}....")
    if node.parent_node:
        print(f"Parent:{node.parent_node.node_id}")


