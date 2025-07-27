import os

from transformers import AutoTokenizer, AutoModel

# 指定选卡，不指定，默认全部
os.environ["CUDA_VISIBLE_DEVICES"] = '0'

model_path = ''

tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)

model = AutoModel.from_pretrained(model_path, device_map='auto', trust_remote_code=True)

model.chat(
    tokenizer=tokenizer,
    prompt='你好',
    history=[],
    temperature=0.1,
    top_p=0.8,
    top_k=20
)
