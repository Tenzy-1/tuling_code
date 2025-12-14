import os
from langchain_classic.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# 连接 MySQL 数据库
db_user = os.getenv("DB_USER", "root")
db_password = os.getenv("DB_PASSWORD", "")
db_host = os.getenv("DB_HOST", "127.0.0.1")
db_port = os.getenv("DB_PORT", "3306")
db_name = os.getenv("DB_NAME", "bookmall")
db = SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}")

# print("哪种数据库：",db.dialect)
# print("获取数据库表：",db.get_usable_table_names())
# # 执行查询
# res = db.run("select * from yonghu")
# print("查询结果：",res)

# 加上大模型
llm = ChatOpenAI(
    model = "qwen-plus",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url = os.getenv("DASHSCOPE_BASE_URL")
)

chain = create_sql_query_chain(llm=llm,db=db)
sql_select_sentence = chain.invoke({"question":"哪一种类型的书被定的最多的前三个,只生成查询语句","table_names_to_use":["order_product","category"]})
print(sql_select_sentence)

# 这个地方如果输出错误去，需要更换模型
result = db.run(sql_select_sentence[10:])
print(result)

