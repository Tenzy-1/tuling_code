from torch.utils.data import Dataset
from datasets import load_from_disk
"""
    数据集
"""
class Dataset(Dataset):

    # 初始化
    def __init__(self,split):
        # 从磁盘中加载数据
        self.dataset = load_from_disk(r"D:\tuling\code\tuling_code\HuggingFace_module\3-datasets_test\data\ChnSentiCorp")
        # 获取数据集的指定部分
        if split == "train":
            # 训练集
            self.dataset = self.dataset["train"]
        elif split == "test":
            # 测试集
            self.dataset = self.dataset["test"]
        elif split == "validation":
            # 验证集
            self.dataset = self.dataset["validation"]
        else:
            print("split参数名称错误")

    # 获取数据集长度
    def __len__(self):
        return len(self.dataset)

    # 对数据做定制化处理
    def __getitem__(self,item):
        text =  self.dataset[item]["text"]
        label = self.dataset[item]["label"]
        return text,label

if __name__ == "__main__":
    dataset = Dataset("validation")
    for data in dataset:
        print(data)