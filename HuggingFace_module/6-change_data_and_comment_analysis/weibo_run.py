import torch
from weibo_data import WeiboDataset
from weibo_net import Model
from transformers import BertTokenizer


DEVICE =  torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = Model().to(DEVICE)

# 标签
names = ["like","disgust",
                "happiness",
                "sadness",
                "anger",
                "surprise",
                "fear",
                "none"]

token = BertTokenizer.from_pretrained("bert-base-chinese")

def collate_fn(data):
    sentes = []
    sentes.append(data)
    data = token.batch_encode_plus(
        batch_text_or_text_pairs=sentes,
        max_length=500,
        padding="max_length",
        truncation=True,
        return_tensors="pt",
        return_attention_mask=True,
        return_token_type_ids=True
    )
    input_ids = data["input_ids"]
    attention_mask = data["attention_mask"]
    token_type_ids = data["token_type_ids"]

    return input_ids,attention_mask,token_type_ids

def test():
    # 加载测试集
    model.load_state_dict(torch.load(r"D:\Model\Langchain\LangChainCode\pythonProject\HuggingFace_module\6-change_data_and_comment_analysis\epoch_3_bert_weibo.pth"))

    # 开启测试类
    model.eval()
    while True:
        data = input("请输入测试数据：")
        input_ids,attention_mask,token_type_ids = collate_fn(data)
        input_ids,attention_mask,token_type_ids = (input_ids.to(DEVICE),attention_mask.to(DEVICE),token_type_ids.to(DEVICE))

        with torch.no_grad():
            out = model(input_ids,attention_mask,token_type_ids)
            out = out.argmax(dim=1)
            print("模型判定：", names[out], "\n")

if __name__ == '__main__':
    test()






