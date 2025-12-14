from llama_index.core import VectorStoreIndex,SimpleDirectoryReader
from llama_index.retrievers.bm25 import BM25Retriever
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.indices.vector_store.retrievers import VectorIndexRetriever
from llama_index.core.workflow import(
    Workflow,
    StartEvent,
    StopEvent,
    Context,
    step,
    Event,
)
from llama_index.core.postprocessor import SimilarityPostprocessor
from llama_index.core.schema import NodeWithScore,QueryBundle
from llama_index.core.response_synthesizers import get_response_synthesizer
from typing import List
import asyncio

# 定义工作流中的事件类型
class QueryEvent(Event):
    """查询事件"""
    query: str

class VectorRetrievalEvent(Event):
    """向量检索事件"""
    nodes: List[NodeWithScore]
    query:str

class BM25RetrievalEvent(Event):
    """关键词检索事件"""
    nodes: List[NodeWithScore]
    query: str

class PostProcessingEvent(Event):
    """后处理事件"""
    nodes: List[NodeWithScore]
    query: str

class ResponseEvent(Event):
    """响应事件"""
    response: str
    source_nodes:List[NodeWithScore]

# RAG 工作流类
class RAGWorkflow(Workflow):
    def __init__(self,retriever:VectorIndexRetriever,
                 bm25_retriever:BM25Retriever):
        super().__init__()
        self.retriever = retriever
        self.bm25_retriever = bm25_retriever
        self.postprocessor = SimilarityPostprocessor(similarity_cutoff=0.5)
        self.response_synthesizer = get_response_synthesizer()

    @step
    async def query(self, ctx:Context,ev:StartEvent) -> QueryEvent:
        """
            步骤1：处理用户查询
        :param ctx:
        :param ev:
        :return:
        """
        query = ev.query
        print(f"🔍接受查询：{query}")
        processed_query = query.strip()
        return QueryEvent(query=processed_query)

    @step
    async def vector_retrieval_step(self, ctx:Context,ev:QueryEvent) -> BM25RetrievalEvent | None:
        """
            步骤2：vector向量数据库检索相关文档
        :param ctx:
        :param ev:
        :return:
        """
