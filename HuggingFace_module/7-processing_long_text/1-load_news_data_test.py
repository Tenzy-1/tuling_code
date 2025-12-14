from datasets import load_dataset

datasets =  load_dataset("csv", data_files=r"D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\7-long_text\data\test.csv",split="train")
print(datasets)

for dataset in  datasets:
    print(dataset)