from datasets import load_dataset

# 加载数据集
dataset = load_dataset("lansinuote/ChnSentiCorp")

# 将整个数据集保存到本地目录（包含训练集、验证集等所有划分）
dataset.save_to_disk("data/ChnSentiCorp")
print("数据集已经保存到本地")
