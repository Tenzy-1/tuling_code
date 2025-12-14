# 加载预训练模型
from transformers import BertModel
import torch

# 定义训练设备
DEVICE = torch.device("xpu" if torch.cuda.is_available() else "cpu")
# 加载预训练模型，并放入训练设备中
pretrained = BertModel.from_pretrained("bert-base-chinese").to(DEVICE)
# 查看加载情况
print(pretrained)
print("-"*33)
print(pretrained.embeddings.word_embeddings)

# 定义下游模型任务（将主干网络所提取的特征进行分类）
"""
    这是一个模型类：用来定义模型
"""
"""
    该model包含两个部分，一个是bret，另一个是fc，核心是训练fc部分。
    bret负责对文本特征及逆行处理，编码成我们所需要的768个向量。
    fc是将训练出来的全连接，按照我们的需求进行二分类处理。
"""
class Model(torch.nn.Module):
    def __init__(self):
        super().__init__()
        # 一层全连接
        self.fc = torch.nn.Linear(768,2) #768：输入为768，2：为2分类任务

    # 执行前向传播
    """
        input_ids:输入的文本
            将文本中的每个词或子词（token）映射到预训练模型词汇表中的唯一整数ID。
            将原始文本转换为模型可理解的数字序列。
        attention_mask:二进制掩码
            指示哪些位置是有效 token（1），哪些是填充的无效 token（0）
            在处理批量数据时，不同句子可能被填充（padding）到相同长度，attention_mask 告诉模型忽略填充部分。
        token_type_ids:文本类型
            区分输入中的不同句子或段落（如问答任务中的问题和答案）。
            帮助模型识别句子边界，常用于处理句子对任务。
    """
    def forward(self,input_ids,attention_mask,token_type_ids):
        # 上游任务不参与训练
        with torch.no_grad():
            # 获取上游任务提取的特征
            out = pretrained(input_ids=input_ids,attention_mask=attention_mask,token_type_ids=token_type_ids)

        # 下游任务参与训练
        # out.last_hidden_state[:,0]:提取模型输出的 [CLS] 标志的隐藏状态，并通过全连接层进行分类或特征映射。
        out = self.fc(out.last_hidden_state[:,0])
        out = out.softmax(dim=1) # softmax：将输出转换为概率 dim：维度是1
        return out