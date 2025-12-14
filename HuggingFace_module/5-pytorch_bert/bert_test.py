import torch
from bert_data import Dataset
from bert_net import Model
from torch.utils.data import DataLoader
from transformers import BertTokenizer # BertTokenizer：分词器

"""
    1.train：训练模型，2.test：训练模型，3：run：推演模型
    test：测试模型，不进行训练，与训练集进行对比
"""

# 定义训练设备
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# 定义轮次
EPOCH = 35

# 对自定义函数进行编码处理
def collate_fn(data):
    sente = [i[0] for i in data]
    label = [i[1] for i in data]
    # 编码
    data = token.batch_encode_plus(
        batch_text_or_text_pairs=sente,
        truncation=True,
        padding="max_length",
        max_length=500,
        return_tensors="pt", # 返回pytorch张量
        return_length=True
    )
    input_ids = data["input_ids"]
    attention_mask = data["attention_mask"]
    token_type_ids = data["token_type_ids"]
    labels = torch.LongTensor(label)

    return input_ids,attention_mask,token_type_ids,labels

token = BertTokenizer.from_pretrained("bert-base-chinese")

# 创建数据集
train_dataset = Dataset("test")
# 创建DataLoader
train_loader = DataLoader(
    dataset=train_dataset,
    batch_size=32, # 批量处理，一批32个
    shuffle=True, #打乱数据
    drop_last=True, # 最后一批不足32个，丢弃
    collate_fn=collate_fn
)

if __name__ == "__main__":
    acc = 0
    total = 0
    # 开始训练
    print(DEVICE)
    model = Model().to(DEVICE)
    model.load_state_dict(torch.load(r"D:\tuling\code\tuling_code\HuggingFace_module\5-pytorch_bert\save_results\epoch_3_bert.pt"))

    # 开启评估模式
    model.eval()
    for epoch in range(EPOCH):
        for i,(input_ids,attention_mask,token_type_ids,labels) in enumerate(train_loader):
            # 将数据放在DEVICE上
            input_ids,attention_mask,token_type_ids,labels = (
                input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE),labels.to(DEVICE))

            out = model(input_ids,attention_mask,token_type_ids)
            # 从模型输出的概率分布中提取每个样本预测的类别索引。
            out = out.argmax(dim=1) # dim=1: 标识沿着一维
            # 计算总的精确度
            acc = acc + (out == labels).sum().item()
            total = total + len(labels)
            print("第{}轮-epoch,第{}批-batch,精度-acc:{}".format(epoch,i,acc/total))
