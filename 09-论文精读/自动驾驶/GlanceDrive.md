# GlanceDrive

- 论文名称 Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving
- 主要机构 本田研究院、东北大学、本田汽车
- 领域 自动驾驶
- 首次公开 2026 年
- 类型 近期研究 / 技术报告
- 原文 [arXiv 页面](https://arxiv.org/abs/2612.12009) · [本地 PDF](../论文原文/2612.12009.pdf)
- 本地原文 `09-论文精读/论文原文/2612.12009.pdf`

## 中文摘要

针对驾驶视觉语言动作模型的延迟，提出按需更新视觉上下文并单次前向选择决策的框架。

## 核心点

1. **Look、Glance、Hold 策略按需更新视觉信息。**
2. **单次前向对候选决策评分。**
3. **实时协议在推理期间继续推进车辆状态。**

## 阅读与验证

- 先阅读方法部分，画出 GlanceDrive 的输入、关键模块和输出。
- 查看实验设置及消融，核对数据、计算预算、比较基线和指标。
- 中文摘要为对原文的概括。预印本结果需结合版本与评估条件理解。

## 自查与参考答案

1. 本文的主要技术机制是什么？

   <details><summary>参考答案</summary>

   Look、Glance、Hold 策略按需更新视觉信息。

   </details>

2. 阅读实验时应重点验证什么？

   <details><summary>参考答案</summary>

   实时协议在推理期间继续推进车辆状态。同时检查实验是否控制数据和计算预算。

   </details>
