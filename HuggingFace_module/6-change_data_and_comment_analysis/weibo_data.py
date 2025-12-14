from datasets import load_dataset
from torch.utils.data import Dataset

"""
    数据集
    1.__init__ :本地加载csv
    2.__len__ :获取数据集长度
    3.__getitem__ :对数据做定制化处理
"""

class WeiboDataset(Dataset):
    def __init__(self,split):
        # 从磁盘中加载csv
        self.dataset = load_dataset(path='csv',data_files=rf'D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\6-change_data_and_comment_analysis\data\Weibo\{split}.csv',split="train")

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self,item):
        text = self.dataset[item]["text"]
        label = self.dataset[item]["label"]
        return text,label

if __name__ == "__main__":
    # test_dataset = WeiboDataset("test")
    # for test_data in test_dataset:
    #     print(test_data)

    # train_dataset = WeiboDataset("train")
    # for train_data in train_dataset:
    #     print(train_data)

    val_dataset = WeiboDataset("validation")
    for val_data in val_dataset:
        print(val_data)