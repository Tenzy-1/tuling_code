import torch
from transformers import BertModel, BertConfig

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(DEVICE)
# 更换模型需要关注输入输出部分
# configuration = BertConfig.from_pretrained("yechen/bert-large-chinese")
configuration = BertConfig.from_pretrained("bert-base-chinese")
configuration.max_position_embeddings = 1500
print(configuration)

token = BertModel(configuration).to(DEVICE)
print(token.embeddings.position_embeddings)
print(token)

class NewsModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = torch.nn.Linear(768, 10)

    # def forward(self,input_ids, attention_mask, token_type_id):
    #     with torch.no_grad():
    #         out = token(input_ids=input_ids, attention_mask=attention_mask, token_type_ids=token_type_id)
    #
    #     out = self.fc(out.last_hidden_state[:,0])
    #     out = out.softmax(dim=1)
    #     return out

    # embeddings,encoder和pooler被包含在BertModel中
    def forward(self,input_ids, attention_mask, token_type_id):
        attention_mask = attention_mask.to(torch.float)
        # 让embeddings参与训练
        embedding_output = token.embeddings(input_ids=input_ids)
        attention_mask = attention_mask.unsqueeze(1).unsqueeze(2) #[N,1,1,sequence_length]
        attention_mask = attention_mask.to(embedding_output.dtype)

        # 冻结encoder和pooler部分，使用torch.no_grad()来节省显存
        with torch.no_grad():
            encoder_outputs = token.encoder(embedding_output, attention_mask=attention_mask)
        # 分类任务只使用encoder_output的[CLS]的token
        out = self.fc(encoder_outputs.last_hidden_state[:,0])

        # 训练的时候都使用交叉熵则不需要
        # out = out.softmax(dim=1) # softmax：将输出转换为概率 dim：维度是1

        return out