import torch
from bert_net import Model
from transformers import BertTokenizer # BertTokenizer：分词器

"""
    1.train：训练模型，2.test：训练模型，3：run：推演模型
    run：推演模型
"""

# 定义训练设备
DEVICE = torch.device("xpu" if torch.cuda.is_available() else "cpu")
model = Model().to(DEVICE)

# 标签
names = ["负向评价","正向评价"]

token = BertTokenizer.from_pretrained("bert-base-chinese")

# 对自定义函数进行编码处理
# run的时候只有输入没有标签，只有sente没有label，要求用户从控制台输入
def collate_fn(data):
    sente = []
    sente.append(data)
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

    return input_ids,attention_mask,token_type_ids

def test():
    model.load_state_dict(torch.load(r"D:\tuling\code\tuling_code\HuggingFace_module\5-pytorch_bert\save_results\epoch_3_bert.pt")) # 加载模型权重
    # 开启评估模式
    model.eval()
    while True:
        # 创建数据
        data = input("请输入测试数据(输入'q'退出)：")
        if data == "q":
            print("测试结束 ")
            break
        input_ids,attention_mask,token_type_ids = collate_fn(data)
        input_ids, attention_mask, token_type_ids = (
            input_ids.to(DEVICE), attention_mask.to(DEVICE), token_type_ids.to(DEVICE))

        # 执行前向传播
        with torch.no_grad():
            out = model(input_ids, attention_mask, token_type_ids) # 将值输入到模型得到输出结果
            out = out.argmax(dim=1) # 将输出结果进行判定
            print("模型判定：",names[out],"\n")

if __name__ == "__main__":
    test()