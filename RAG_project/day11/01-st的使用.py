import  streamlit as st
import  pandas as pd

# 文本组件
st.title("hello world")
st.header("这是一个一级标题")
st.subheader("这是一个二级标题")
st.text("这是一个文本组件")
st.write("这是文本")
st.markdown("# 这是一个markdown组件")
st.markdown("## 这是一个markdown组件")
st.markdown("### 这是一个markdown组件")

# 数据组件
st.dataframe(pd.DataFrame())
st.table([1,2,3]) # 显示DataFrame
st.json({'key':'value'}) # 显示json

text = st.text_input("输入文本")      # 文本输入
number = st.number_input("输入数字")   # 数字输入
date = st.date_input("选择日期")       # 日期选择
time = st.time_input("选择时间")       # 时间选择
is_checked = st.checkbox("复选框")    # 复选框
selected = st.radio("单选按钮", ['1', '2', '3', '4']) # 单选按钮
multi = st.multiselect("多选", ['1', '2', '3', '4'])  # 多选下拉
slider = st.slider("滑块", 0, 100)     # 滑块
st.button("确认")              # 按钮
st.file_uploader("上传文件")   # 文件上传

# 侧拉框
# 所有输入组件添加sidebar前缀即可放入侧边栏
st.sidebar.selectbox("选项",['1','2','3','4'])

# 分裂布局
col1, col2 = st.columns(2)
with col1:
    st.text("左边")
    st.text("这是左边")
    st.text("左边这一列")
with col2:
    st.text("右边")
    st.text("这是右边")
    st.text("右边这一列")

# 标签页
tab1, tab2 = st.tabs(["主页", "分析"])

with tab1:
    st.write("主页内容")
    st.write("主页内容一")
    st.write("主页内容二")
    st.write("主页内容三")
with tab2:
    st.write("分析内容")
    st.write("分析内容一")
    st.write("分析内容二")
    st.write("分析内容三")

# 容器
container = st.container()
container.write("容器内的内容")

with open("111111.txt", "rb") as f:
    st.download_button("下载", f, file_name="111111.txt") # 下载文件