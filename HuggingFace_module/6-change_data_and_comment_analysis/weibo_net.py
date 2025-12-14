import torch
from transformers import BertModel

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(DEVICE)

pretrained =  BertModel.from_pretrained("bert-base-chinese").to(DEVICE)
print(pretrained)

class Model(torch.nn.Module):
    def __init__(self):
        super().__init__()
        """
            上游模型：Bert
            下游模型：self.fc
        """
        # 一层全连接，768种，8分类任务（即多分类任务）
        self.fc = torch.nn.Linear(768,8) # linear：线性连接层

    # 执行前向传播
    def forward(self,input_ids,attention_mask,token_type_ids):
        # 上游不参与任务，只提取特征
        with torch.no_grad():
            # 获取上游任务提取的特征
            out = pretrained(input_ids=input_ids,attention_mask=attention_mask,token_type_ids=token_type_ids)
        # 下游任务参与训练
        out = self.fc(out.last_hidden_state[:,0])
        out = out.softmax(dim=1) # softmax：将输出转换为概率 dim：维度是1
        return out