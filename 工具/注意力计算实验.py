#!/usr/bin/env python3
"""用标准库计算一个查询对多个键值的缩放点积注意力。"""
import math

def attention(query, keys, values, visible=None):
    if not keys or len(keys) != len(values):
        raise ValueError("键和值必须非空且数量一致")
    if any(len(k) != len(query) for k in keys):
        raise ValueError("查询与键的维度必须一致")
    if any(len(v) != len(values[0]) for v in values):
        raise ValueError("值向量维度必须一致")
    indices = list(range(len(keys))) if visible is None else list(visible)
    if not indices:
        raise ValueError("至少需要一个可见位置")
    scores = [sum(a*b for a,b in zip(query,keys[i])) / math.sqrt(len(query)) for i in indices]
    maximum = max(scores)
    exp = [math.exp(s-maximum) for s in scores]
    weights = [v/sum(exp) for v in exp]
    output = [sum(w*values[i][j] for w,i in zip(weights,indices)) for j in range(len(values[0]))]
    return weights,output

if __name__ == "__main__":
    for visible in (None,[0]):
        w,o=attention([1,0],[[1,0],[0,1]],[[2,0],[0,2]],visible)
        print("可见位置",visible,"权重", [round(x,3) for x in w],"输出",[round(x,3) for x in o])
