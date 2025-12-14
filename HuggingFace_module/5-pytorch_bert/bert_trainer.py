import torch
from bert_data import Dataset
from bert_net import Model
from torch.utils.data import DataLoader
from transformers import BertTokenizer # BertTokenizer：分词器
from torch.optim import Adam # Adam：优化器

"""
    1.train：训练模型，2.test：训练模型，3：run：推演模型
    trainer：训练器
"""

# 定义训练设备
DEVICE = torch.device("OPenCL" if torch.cuda.is_available() else "xpu")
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
train_dataset = Dataset("train")

# 创建DataLoader
train_loader = DataLoader(
    dataset=train_dataset,
    batch_size=32, # 批量处理，一批32个
    shuffle=True, #打乱数据
    drop_last=True, # 最后一批不足32个，丢弃
    collate_fn=collate_fn
)

if __name__ == "__main__":
    # 开始训练
    print(DEVICE)
    model = Model().to(DEVICE)
    optimizer = Adam(model.parameters(),lr=0.001) # 优化器：优化模型参数，lr为初始的学习率
    loss_func = torch.nn.CrossEntropyLoss() # 损失函数：交叉熵损失函数

    # 开启训练模式
    model.train()
    for epoch in range(EPOCH):
        for i,(input_ids,attention_mask,token_type_ids,labels) in enumerate(train_loader):
            # 将数据放在DEVICE上
            input_ids,attention_mask,token_type_ids,labels = (
                input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE),labels.to(DEVICE))

            # 执行前向计算得到输出
            out = model(input_ids,attention_mask,token_type_ids)
            # 计算损失
            loss = loss_func(out,labels)
            # 清空权重梯度
            optimizer.zero_grad()
            # 反向传播
            loss.backward()
            # 更新梯度
            optimizer.step()

            if i % 5 == 0:
                out = out.argmax(dim=1)
                # acc：精度。(out == labels).sum()：把输出与目标值相等的结果求和（即求出数据量），.item()取成标量，/ len(labels)：除以长度
                acc = (out == labels).sum().item() / len(labels)
                print("第{}轮-epoch:,第{}批-i:,损失函数-loss:{},精度-acc:{}".format(epoch+1,i+1,loss.item(),acc))

        # 保存模型
        torch.save(model.state_dict(),r"D:\tuling\code\tuling_code\HuggingFace_module\5-pytorch_bert\save_results\epoch_{}_bert.pt".format(epoch))
        print("第{}轮训练完成".format(epoch),"参数保存成功")
