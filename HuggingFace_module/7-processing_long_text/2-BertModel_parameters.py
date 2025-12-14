from transformers import BertModel
import torch
"""
BertModel( 
  (embeddings): BertEmbeddings( 
    (word_embeddings): Embedding(21128, 768, padding_idx=0) 用于处理输入input_ids
    (position_embeddings): Embedding(512, 768) 处理max_length，此时能处理的最大长度是512
    (token_type_embeddings): Embedding(2, 768)
    (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
    (dropout): Dropout(p=0.1, inplace=False)
  )
  (encoder): BertEncoder(
    (layer): ModuleList(
      (0-11): 12 x BertLayer(
        (attention): BertAttention(
          (self): BertSdpaSelfAttention(
            (query): Linear(in_features=768, out_features=768, bias=True)
            (key): Linear(in_features=768, out_features=768, bias=True)
            (value): Linear(in_features=768, out_features=768, bias=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
          (output): BertSelfOutput(
            (dense): Linear(in_features=768, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
        (intermediate): BertIntermediate(
          (dense): Linear(in_features=768, out_features=3072, bias=True)
          (intermediate_act_fn): GELUActivation()
        )
        (output): BertOutput(
          (dense): Linear(in_features=3072, out_features=768, bias=True)
          (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
          (dropout): Dropout(p=0.1, inplace=False)
        )
      )
    )
  )
  (pooler): BertPooler(
    (dense): Linear(in_features=768, out_features=768, bias=True)
    (activation): Tanh()
  )
)
"""

# 原数据
token = BertModel.from_pretrained("bert-base-chinese")
# print(token)

"""
    修改以后必须参与训练：因为此修改相当于修改模型的结构，模型的结构修改后，被修改的那一层必须参与训练
"""
# 修改(word_embeddings): Embedding(21128, 768, padding_idx=0)
token.embeddings.word_embeddings = torch.nn.Embedding(21130,768,padding_idx=0)
# 修改(position_embeddings): Embedding(512, 768)
token.embeddings.position_embeddings = torch.nn.Embedding(1500,768)
print(token)