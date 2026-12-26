# FastViT

- 论文名称 FastViT: A Fast Hybrid Vision Transformer using Structural Reparameterization
- 主要机构 Apple
- 领域 大模型
- 首次公开 2023 年
- 类型 经典研究 / 技术报告
- 原文 [arXiv 页面](https://arxiv.org/abs/2303.14189) · [本地 PDF](../论文原文/2303.14189.pdf)
- 本地原文 `09-论文精读/论文原文/2303.14189.pdf`

## 中文摘要

提出面向低延迟视觉推理的混合 Transformer，利用结构重参数化减少推理阶段访存开销。

## 核心点

1. **RepMixer 合并训练时结构。**
2. **卷积与注意力组合平衡速度和精度。**
3. **端侧延迟需在目标设备实测。**

## 阅读与验证

- 先阅读方法部分，画出 FastViT 的输入、关键模块和输出。
- 查看实验设置及消融，核对数据、计算预算、比较基线和指标。
- 中文摘要为对原文的概括。预印本结果需结合版本与评估条件理解。

## 自查与参考答案

1. 本文的主要技术机制是什么？

   <details><summary>参考答案</summary>

   RepMixer 合并训练时结构。

   </details>

2. 阅读实验时应重点验证什么？

   <details><summary>参考答案</summary>

   端侧延迟需在目标设备实测。同时检查实验是否控制数据和计算预算。

   </details>
