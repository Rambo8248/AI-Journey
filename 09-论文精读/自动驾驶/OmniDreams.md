# OmniDreams

- 论文名称 NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation
- 主要机构 NVIDIA
- 领域 自动驾驶
- 首次公开 2026 年
- 类型 近期研究 / 技术报告
- 原文 [arXiv 页面](https://arxiv.org/abs/2606.03159) · [本地 PDF](../论文原文/2606.03159.pdf)
- 本地原文 `09-论文精读/论文原文/2606.03159.pdf`

## 中文摘要

从 Cosmos 视频模型继续训练动作条件生成模型，以实时自回归视频支持自动驾驶闭环仿真研究。

## 核心点

1. **动作影响后续观测形成闭环。**
2. **视频生成支持动态场景扩展。**
3. **长时误差和仿真真实性需要评估。**

## 阅读与验证

- 先阅读方法部分，画出 OmniDreams 的输入、关键模块和输出。
- 查看实验设置及消融，核对数据、计算预算、比较基线和指标。
- 中文摘要为对原文的概括。预印本结果需结合版本与评估条件理解。

## 自查与参考答案

1. 本文的主要技术机制是什么？

   <details><summary>参考答案</summary>

   动作影响后续观测形成闭环。

   </details>

2. 阅读实验时应重点验证什么？

   <details><summary>参考答案</summary>

   长时误差和仿真真实性需要评估。同时检查实验是否控制数据和计算预算。

   </details>
