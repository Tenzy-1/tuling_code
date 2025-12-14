from datasets import load_from_disk

# 在线加载数据
# dataset = load_dataset(path = "NousResearch/hermes-function-calling-v1",split="train")
# print(dataset)

# 加载本地磁盘数据
dataset = load_from_disk("/HuggingFace_module/3-datasets_test\data\ChnSentiCorp")
print(dataset)
print("-"*33)

# 取出测试集
test_dataset = dataset["test"]
for test_data in test_dataset:
    print(test_data)
