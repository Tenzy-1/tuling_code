import torch
from torch.utils.data import DataLoader
from transformers import BertTokenizer
from weibo_net import Model
from weibo_data import  WeiboDataset

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

EPOCH = 35

token = BertTokenizer.from_pretrained("bert-base-chinese").to(DEVICE)

test_datasets = WeiboDataset('test')

def collate_fn(data):
    sente = [i[0] for i in data]
    label = [i[1] for i in data]

    data = token.batch_encode_plus(
        batch_text_or_text_pairs=sente,
        truncation=True,
        padding="max_length",
        max_length=500,
        return_tensors="pt", # 返回pytorch张量
        return_length=True,
    )

    input_ids = data["input_ids"]
    attention_mask = data["attention_mask"]
    token_type_ids = data["token_type_ids"]
    labels = torch.LongTensor(label)
    return input_ids,attention_mask,token_type_ids,labels

test_loader = DataLoader(
    dataset=test_datasets,
    batch_size=32,
    shuffle=True,
    drop_last=True,
    collate_fn=collate_fn
)

if __name__ == '__main__':
    print(DEVICE)
    model = Model().to(DEVICE)
    acc = 0
    total = 0
    model.load_state_dict(torch.load(r"D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\6-change_data_and_comment_analysis\epoch_3_bert_weibo.pth"))

    model.eval()
    for epoch in range(EPOCH):
        for i,(input_ids,attention_mask,token_type_ids,labels) in enumerate(test_loader):
            input_ids,attention_mask,token_type_ids,labels = (
                input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE),labels.to(DEVICE))

            out = model(input_ids,attention_mask,token_type_ids)
            out = out.argmax(dim=1)
            acc = acc + (out == labels).sum().item()
            total = total + len(labels)
            print("第{}轮-epoch,第{}批-batch,精度-acc:{}".format(epoch,i,acc/total))