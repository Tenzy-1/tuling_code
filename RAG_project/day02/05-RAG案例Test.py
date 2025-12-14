import chromadb
from distributed.utils_test import client
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer
from openai import OpenAI
import os
from dotenv import load_dotenv

# 重叠分割
def split_window_chunks(text,longest_chunk,overlap):
    return [text[i:i+longest_chunk] for i in range(0, len(text),overlap)]

# 上传文档并进行分割
def extract_text_from_pdf(filename,page_numbers=None):
    paragraphs = []
    full_text = ""
    for i,page_layout in enumerate(extract_pages(filename)):
        if page_numbers is not None and i not in page_numbers:
            continue
        for element in page_layout:
            if isinstance(element,LTTextContainer):
                full_text = full_text + element.get_text().replace("\n","").replace(" ","")

    if full_text:
        text_chunks = split_window_chunks(full_text,250,100)
        for text_chunk in text_chunks:
            paragraphs.append(text_chunk)
    return paragraphs

class MyVectorDBConnector:
    def __init__(self):
        self.db = chromadb.Client()
        self.collection = self.db.get_or_create_collection(name = "demo")

    def get_embeddings(self,texts,model="text-embedding-v2"):
        data = client.embeddings.create(input=texts,model=model).data
        return [x.embedding for x in data]

    def add_documents(self,instructions):
       embeddings = self.get_embeddings(instructions)
       self.collection.add(
           embeddings=embeddings,
           documents=instructions,
           ids=[f"id{i}" for i in range(len(instructions))]
       )

    def search(self,query,n_results):
        results = self.collection.query(
            query_embeddings=self.get_embeddings([query]),
            n_results=n_results
        )
        return results

class RAG_bot:
    def __init__(self,vector_db,n_res):
        self.vector_db = vector_db
        self.n_res = n_res

    def get_completion(self,prompt,model="qwen-turbo"):
        messages = [{"role":"user","content":prompt}]
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )
        return response.choices[0].message.content

    def chat(self,query):
        search_data = self.vector_db.search(query,self.n_res)
        print("search_data['documents']",search_data['documents'])

        prompt = prompt_template.replace('__INFO__','\n'.join(search_data['documents'][0])).replace('__QUERY__',query)
        print("prompt",prompt)
        response = self.get_completion(prompt)
        print("AI回复的内容",response)

if __name__ == '__main__':
    load_dotenv()
    client = OpenAI(api_key=os.getenv("DASHSCOPE_API_KEY"),
                    base_url=os.getenv("DASHSCOPE_BASE_URL"))

    prompt_template = """
        你是一个问答机器人。
        你的任务是根据下述给定的已知信息回答用户问题。
        确保你的回复完全依据下述已知信息。不要编造答案。
        如果下述已知信息不足以回答用户的问题，请直接回复"我无法回答您的问题"。
            
        已知信息:
        __INFO__
    
        用户问：
        __QUERY__
    
        请用中文回答用户问题。
        """

    page_data = extract_text_from_pdf("财务管理文档.pdf",page_numbers=[1,2,3])
    print("page_data",page_data)
    print("-"*35)
    vector_db = MyVectorDBConnector()
    vector_db.add_documents(page_data)

    rag_bot = RAG_bot(vector_db,n_res=3)
    rag_bot.chat("财务管理权限划分")