from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import AIMessage

# 创建历史信息对象
history = ChatMessageHistory()

# user类
history.add_user_message("hi!")
history.add_user_message("你好")

# ai类
history.add_ai_message("whats up?")
# history.add_message(AIMessage(content="I don't know"))

print(history.messages)

