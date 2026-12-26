#!/usr/bin/env python3
"""演示基于词项重叠的检索，便于检查召回与证据。"""
import re
from collections import Counter

DOCS = {
    "A":"attention 查询 键 值 权重",
    "B":"MoE 专家 路由 稀疏 计算",
    "C":"KV 缓存 历史 键 值 推理",
    "D":"DPO 偏好 数据 对齐",
}
def terms(text):
    return Counter(re.findall(r"[a-zA-Z0-9]+|[\u4e00-\u9fff]+",text.lower()))
def search(query):
    q=terms(query)
    return sorted(((sum((q & terms(v)).values()),k,v) for k,v in DOCS.items()),reverse=True)
if __name__=="__main__":
    for score,key,doc in search("KV 缓存 键 值"):
        print(score,key,doc)
