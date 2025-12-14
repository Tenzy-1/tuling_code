# 加载所需要的库
import os
from dotenv import load_dotenv
from langchain_community.tools import TavilySearchResults
load_dotenv()

# 查询Tavily搜索API并返回json的工具
search = TavilySearchResults(tavily_api_key=os.getenv("TAVILY_API_KEY"))
# 查询执行,能第哦啊用invoke(说明是一个可运行单元，一个runnable对象)
results = search.invoke("目前市场上的苹果手机16的售价是多少?")

for item in results:
    print(item["content"])
