# DeepSeek-R1

- 论文名称 DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning
- 主要机构 DeepSeek
- 领域 大模型
- 首次公开 2025 年
- 类型 近期研究 / 技术报告
- 原文 [arXiv 页面](https://arxiv.org/abs/2501.12948) · [本地 PDF](论文原文/2501.12948.pdf)
- 本地原文 `09-论文精读/论文原文/2501.12948.pdf`

## 中文摘要

研究通过强化学习激发数学和代码等可验证推理能力，并用生成数据蒸馏较小模型。

## 核心点

1. **R1-Zero 探索直接强化学习。**
2. **R1 加入冷启动与多阶段训练。**
3. **蒸馏将推理行为迁移到小模型。**

## 阅读与验证

- 先阅读方法部分，画出 DeepSeek-R1 的输入、关键模块和输出。
- 查看实验设置及消融，核对数据、计算预算、比较基线和指标。
- 中文摘要为对原文的概括。预印本结果需结合版本与评估条件理解。

## 自查与参考答案

1. 本文的主要技术机制是什么？

   <details><summary>参考答案</summary>

   R1-Zero 探索直接强化学习。

   </details>

2. 阅读实验时应重点验证什么？

   <details><summary>参考答案</summary>

   蒸馏将推理行为迁移到小模型。同时检查实验是否控制数据和计算预算。

   </details>
