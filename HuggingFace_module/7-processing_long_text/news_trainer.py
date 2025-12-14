from transformers import BertTokenizer
from news_net import NewsModel
from news_data import NewsDataset
import torch
from torch.utils.data import DataLoader
from torch.optim import AdamW

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(DEVICE)
EPOCHS = 35
token = BertTokenizer.from_pretrained("bert-base-chinese")
print(token)

def collate_fn(data):
    sente = [i[0] for i in data]
    label = [i[1] for i in data]
    data = token.batch_encode_plus(
        batch_text_or_text_pairs=sente,
        padding="max_length",
        truncation=True,
        max_length=1500,
        return_tensors="pt",
        return_length=True
    )
    input_ids = data["input_ids"]
    attention_mask = data["attention_mask"]
    token_type_ids = data["token_type_ids"]
    labels = torch.LongTensor(label)
    return input_ids, attention_mask, token_type_ids, labels

# 加载训练集
train_dataset = NewsDataset("train")

train_dataloader = DataLoader(
    dataset=train_dataset,
    batch_size=32,
    shuffle=True,
    collate_fn=collate_fn,
    drop_last=True
)

if __name__ == '__main__':
    print(DEVICE)
    model = NewsModel().to(DEVICE)
    optimizer = AdamW(model.parameters(), lr=5e-4)
    loss_func = torch.nn.CrossEntropyLoss()

    model.train()
    for epoch in range(EPOCHS):
        for i, (input_ids, attention_mask, token_type_ids, labels) in enumerate(train_dataloader):
            input_ids,attention_mask,token_type_ids,labels = input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE),labels.to(DEVICE)
            out = model(input_ids, attention_mask, token_type_ids)
            loss = loss_func(out, labels)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            if i % 5 == 0:
                out = out.argmax(dim=1)
                acc = (out == labels).sum().item() / len(labels)
                print(f"第{epoch+1}轮-Epoch , 第{i+1}批-Step, 损失函数(收敛)-Loss: {loss.item()}, 准确率-Acc: {acc}")



