from datasets import load_dataset

data = load_dataset(path='csv',data_files=r'D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\6-change_data_and_comment_analysis\data\Weibo\*.csv')

print(data)

for i in data:
    print(i)
