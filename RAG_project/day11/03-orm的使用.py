from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# 创建数据表
# 存放所有表的映射关系
Base = declarative_base()

class User(Base):
    __tablename__ = 'users1'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    age = Column(Integer)

# 链接数据库
# 初始化引擎并创建表
engine = create_engine('mysql+pymysql://root:123456@localhost:3306/spider?charset=utf8mb4')
Base.metadata.create_all(engine)

# 增删改查操作
# 创建和管理数据库会话(Session对象) 游标
Session = sessionmaker(bind=engine)
session = Session()

# 新增记录
new_user = User(name='Alice', age=25)
session.add(new_user)
session.commit()

# 查询记录
users = session.query(User).all()
for user in users:
    print(user.name, user.age)

# 条件查询(按名字)
alice = session.query(User).filter_by(name='Alice').first()
print(alice.name, alice.age)

# 更新数据
alice.age = 30
session.commit()
alice = session.query(User).filter_by(name='Alice').first()
print(alice.name, alice.age)

# 删除数据
session.delete(alice)
session.commit()