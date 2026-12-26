# Circuit Tracing

- 论文名称 Circuit Tracing: Revealing Computational Graphs in Language Models
- 主要机构 Anthropic
- 领域 大模型
- 首次公开 2025 年
- 原文 [机构原文](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) · 本地保存于 `09-论文精读/论文原文/anthropic-circuit-tracing.html`

## 中文摘要

通过可解释替代模型和归因图追踪语言模型内部的部分计算路径，提供研究特定提示下信息流的方法。

## 核心点

1. **跨层转码器近似模型的部分计算。**
2. **归因图连接与输出有关的特征。**
3. **替代模型只能覆盖部分计算，需验证归因可靠性。**

## 阅读与验证

- 对照原文的方法与实验，检查数据、计算预算和基线。
- 中文摘要为概括，实验结论需结合具体设置理解。

## 自查与参考答案

1. 本文最重要的方法是什么？

   <details><summary>参考答案</summary>

   跨层转码器近似模型的部分计算。

   </details>
