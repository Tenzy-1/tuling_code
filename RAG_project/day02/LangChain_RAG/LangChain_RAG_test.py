from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from save_embedding import faiss_conn
import os
from dotenv import load_dotenv
load_dotenv()

prompt = ChatPromptTemplate.from_template(
    """
    <context>
    {context}
    </context>
    
    问题:{input}
    """
)

llm = ChatOpenAI(
    model="qwen-plus",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_BASE_URL"),
)
document_chain=create_stuff_documents_chain(llm, prompt)
retriever = faiss_conn().as_retriever()
retriever.search_kwargs = {"k":3}
chain = create_retrieval_chain(retriever, document_chain)
results = chain.invoke({"input":"以上这些哪一条是最重要的？"})
print(results["answer"])