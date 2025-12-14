
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import CodeSplitter

# 读取文件
documents = SimpleDirectoryReader(input_files=['data/demo.py']).load_data()

# 初始化代码分割器
splitter = CodeSplitter(
    language="python",
    chunk_lines=50,
    chunk_lines_overlap=10, # 重叠数量
    max_chars=100, # 最大分割长度
)

"""
    优先保证代码的完整性，如果超出所设的值，那就会强制切分
"""

# 将文档转换成节点
nodes = splitter.get_nodes_from_documents(documents)
for node in nodes:
    print(f"Type:{node.metadata}\nText:{node.text}\n{'='*50}")
