# Diffusion Policy

- 论文名称 Diffusion Policy: Visuomotor Policy Learning via Action Diffusion
- 主要机构 哥伦比亚大学、MIT、Toyota Research Institute 等
- 领域 具身智能
- 首次公开 2023 年
- 类型 经典研究 / 技术报告
- 原文 [arXiv 页面](https://arxiv.org/abs/2303.04137) · [本地 PDF](../论文原文/2303.04137.pdf)
- 本地原文 `09-论文精读/论文原文/2303.04137.pdf`

## 中文摘要

将机器人动作序列视为条件分布，通过迭代去噪生成动作，并结合滚动执行处理多种可行行为。

## 核心点

1. **扩散建模可表达多峰动作分布。**
2. **一次预测动作片段提高时间一致性。**
3. **迭代采样带来推理延迟。**

## 阅读与验证

- 先阅读方法部分，画出 Diffusion Policy 的输入、关键模块和输出。
- 查看实验设置及消融，核对数据、计算预算、比较基线和指标。
- 中文摘要为对原文的概括。预印本结果需结合版本与评估条件理解。

## 自查与参考答案

1. 本文的主要技术机制是什么？

   <details><summary>参考答案</summary>

   扩散建模可表达多峰动作分布。

   </details>

2. 阅读实验时应重点验证什么？

   <details><summary>参考答案</summary>

   迭代采样带来推理延迟。同时检查实验是否控制数据和计算预算。

   </details>
