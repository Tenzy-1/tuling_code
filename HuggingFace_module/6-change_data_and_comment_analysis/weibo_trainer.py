import torch
from torch.optim import AdamW
from torch.utils.data import DataLoader
from transformers import BertTokenizer
from weibo_data import WeiboDataset
from weibo_net import Model

# 定义使用的设备
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(DEVICE)

# 轮次的次数
EPOCHS = 35

pretrained = BertTokenizer.from_pretrained("bert-base-chinese")

def collate_fn(data):
    sente = [i[0] for i in data]
    label = [i[1] for i in data]

    data = pretrained.batch_encode_plus(
        batch_text_or_text_pairs=sente,
        truncation=True,
        padding="max_length",
        max_length=500,
        return_tensors="pt",
        return_length=True
    )

    input_ids = data["input_ids"]
    attention_mask = data["attention_mask"]
    token_type_ids = data["token_type_ids"]
    labels = torch.LongTensor(label)

    return input_ids, attention_mask, token_type_ids, labels

# 创建训练集

# 训练数据
train_dataset = WeiboDataset("train")

# 验证数据:验证集是一个重要的指标，帮助我们判断模型训练的一个状态
val_dataset = WeiboDataset("validation")

# 创建dataloader

# 训练数据
train_dataloader = DataLoader(
    dataset=train_dataset,
    batch_size=32,
    shuffle=True,
    drop_last=True,
    collate_fn=collate_fn
)

# 验证数据
val_dataloader = DataLoader(
    dataset=val_dataset,
    batch_size=32,
    shuffle=True,
    drop_last=True,
    collate_fn=collate_fn
)

if __name__ == "__main__":
    # 开始训练
    print(DEVICE)
    model = Model().to(DEVICE)
    # 使用Adam优化器进行优化
    optimizer = AdamW(model.parameters(), lr=5e-4)
    # 使用交叉熵损失函数
    loss_func = torch.nn.CrossEntropyLoss()

    # 开启训练模式
    model.train()
    for epoch in range(EPOCHS):
        # 验证精度值初始化
        sum_val_acc = 0
        # 验证损失函数值初始化
        sum_val_loss = 0

        # 训练
        # 将数据放在设备上
        for i,(input_ids, attention_mask, token_type_ids,labels) in enumerate(train_dataloader):
            # 将数据放在DEVICE上
            input_ids, attention_mask, token_type_ids, labels = input_ids.to(DEVICE), attention_mask.to(DEVICE), token_type_ids.to(DEVICE), labels.to(DEVICE)

            #  调用Model中的前向传播
            out = model(input_ids,attention_mask,token_type_ids)
            # 计算损失函数
            loss = loss_func(out,labels)
            # 清空权重梯度
            optimizer.zero_grad()
            # 反向传播
            loss.backward()
            # 更新权重
            optimizer.step()
            # 每隔5轮输出一次训练结果
            if i % 5 == 0:
                out = out.argmax(dim=1)
                acc = (out == labels).sum().item() / len(labels)
                print("第{}轮-epoch:,第{}批-i:,损失函数(收敛)-loss:{},精度-acc:{}".format(epoch + 1, i + 1, loss.item(), acc))

        # 模型验证
        for i,(input_ids, attention_mask, token_type_ids,labels) in enumerate(val_dataloader):
            input_ids,attention_mask,token_type_ids,labels = input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE),labels.to(DEVICE)

            out = model(input_ids,attention_mask,token_type_ids)

            loss = loss_func(out,labels)

            out = out.argmax(dim=1)  # softmax：将输出转换为概率 dim：维度是1
            accuracy = (out == labels).sum().item() / len(labels)

            sum_val_loss = sum_val_loss + loss
            sum_val_acc = sum_val_acc + accuracy

        avg_val_loss = sum_val_loss / len(val_dataloader)
        avg_val_acc = sum_val_acc / len(val_dataloader)
        print("第{}轮-epoch:,验证集损失函数-loss:{},验证集精度-acc:{}".format(epoch + 1, avg_val_loss, avg_val_acc))

        torch.save(model.state_dict(),f"./model_save/epoch_{epoch + 1}_bert_weibo.pth")
        print("参数保存成功")

