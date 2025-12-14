from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableMap, RunnableBranch
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

class TravelQASystem:
    def __init__(self,open_api_key,serpapi_api_key,embed_path):
        """ 初始化旅游问答系统核心组件 """

        #初始化语言模型
        self.llm = ChatOpenAI(model="qwen-plus",
                         api_key=open_api_key,
                         base_url=os.getenv("DASHSCOPE_BASE_URL"))
        # 初始化搜索工具
        self.search = TavilySearchResults(tavily_api_key=serpapi_api_key)
        # 初始化嵌入模型
        self.embeddings = HuggingFaceEmbeddings(model_name = embed_path)
        # 构建景点知识库
        self.attraction_data = [
            "故宫：北京地标，明清皇宫，开放时间8:30-17:00",
            "颐和园：皇家园林，昆明湖、长廊等景点",
            "八达岭长城：距离市区70公里，建议游览3-4小时"
        ]
        # 使用内存型向量存储类
        self.vector_store = InMemoryVectorStore.from_texts(
            self.attraction_data,self.embeddings
        )

    # 定义一个流程管道
    def setup_runnable_pipline(self):
        parse_prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content="你是旅游助手，需从用户问题中提取地点和查询类型（天气/景点介绍/行程规划）"),
            ("user", """问题：{user_question}请以JSON格式返回：{{"location": "地点", "type": "查询类型"}}""")
        ])
        # 把用户的问题 解析成一个json字符串{"location": "地点", "type": "查询类型"}
        parse_module = parse_prompt | self.llm | JsonOutputParser()

        """
        RunnableLambda 是 LangChain 中用于将普通函数 /lambda 表达式转换为 “可运行组件” 的类，
        使其能融入 LangChain 的工作流（如与其他 Runnable 串联、使用invoke/ainvoke调用等）。
        这里的 lambda 函数接收一个输入字典x，从中提取"location"字段的值，拼接成"[地点]今日天气"的字符串，
        然后调用self.search.invoke(...)执行查询（假设self.search是一个具备invoke方法的工具，如搜索工具）。
        """
        weather_query = RunnableLambda(lambda x: self.search.invoke(f'{x["location"]}今日天气'))

        """
        左侧：(lambda x: x["location"])这是一个匿名函数，
        作用是从输入数据（假设是字典类型）中提取 location 字段的值。
        例如：若输入 {"location": "北京"}，则输出 北京（作为后续检索的 “查询词”）。

        中间：self.vector_store.as_retriever()vector_store 是向量存储（如 Chroma、FAISS 等），
        as_retriever() 方法会返回一个检索器（Retriever）。
        检索器的作用是：接收一个查询词（如上述的 北京），从向量存储中检索出与该查询最相关的文档
        （通常返回一个文档列表，如 List[Document]）。

        右侧：(lambda x: x[0].page_content)这是另一个匿名函数，作用是从检索器返回的文档列表中，提取第一个文档的 page_content 属性。
        LangChain 的 Document 对象中，page_content 存储文档的具体文本内容。因此这一步会输出检索到的最相关文档的文本。
        """
        attraction_retrieval = ((lambda x: x["location"])
                                | self.vector_store.as_retriever()
                                |(lambda x:x[0].page_content))

        # RunnableMap 并行执行天气查询和景点检索
        data_acquisition = RunnableMap({
            "weather":weather_query,
            "attraction":attraction_retrieval,
            "location":(lambda x:x["location"]),
        })
        # {
        #     "weather":"北京18度",
        #     "attraction":"北京地标，明清皇宫，开放时间8:30-17:00",
        #     "location":"背景"
        # }
        generation_prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content="你是一个专业的旅游顾问，需结合景点信息和天气生成建议"),
            ("user","""地点:{location}
                    景点信息:{attraction}
                    天气情况:{weather}
                    请生成1条行程建议，包含注意事项（如天气相关准备）""")
        ])

        generation_module = generation_prompt | self.llm | (lambda x: x.content.strip())

        """
            RunnableBranch(
                (lambda x: 条件1,执行的代码1),
                (lambda x: 条件2,执行的代码2),
                lambda x: {"location":x["location"],"attraction":attraction_retrieval.invoke(x)} 
            )
        """
        # 把所有的链组合在一起
        self.travel_qa_pipeline = (
            # 阶段1：分析问题：
            parse_module
            | (lambda x:{"location": x["location"],"type": x["type"]})
            # 阶段2：并行获取数据（仅当查询类型为天气或行程时出发）
            # RunnableBranch：根据查询类型选择数据获取路径
            | RunnableBranch(
            (lambda x : "天气" in x["type"],data_acquisition),
            lambda x:{"location":x["location"],"attraction":attraction_retrieval.invoke(x),"weather":"当前无需查询天气信息"}
            )
            # 阶段3：生成回答
            | generation_module
        )

    def process_user_question(self,user_question):
        """ 处理用户提问并返回回答 """
        input_data = {"user_question":user_question}
        response = self.travel_qa_pipeline.invoke(input_data)
        return response

if __name__ == '__main__':
    OPEN_API_KEY = os.getenv("DASHSCOPE_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    # 本地模型
    embed_path = r"D:\tuling\llm\bge-large-zh-v1___5\BAAI\bge-large-zh-v1___5"

    # 初始化系统
    travel_qa = TravelQASystem(OPEN_API_KEY,TAVILY_API_KEY,embed_path)
    travel_qa.setup_runnable_pipline()

    # 用户提问
    user_question = "我想去北京游玩，推荐一些景点"
    response = travel_qa.process_user_question(user_question)

    print(response)



