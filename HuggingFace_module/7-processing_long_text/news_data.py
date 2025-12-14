from datasets import load_dataset
from torch.utils.data import Dataset


class NewsDataset(Dataset):
    def __init__(self, split):
        self.dataset = load_dataset("csv",data_files=rf"D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\7-processing_long_text\data\{split}.csv",split=split)

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, item):
        text = self.dataset[item]["text"]
        label = self.dataset[item]["label"]
        return text, label

if __name__ == '__main__':
    dataset = NewsDataset("train")
    for data in dataset:
        print(data)