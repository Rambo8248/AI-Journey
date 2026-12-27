# 09 · Transformer 纪元（2017–2022）

## 核心问题

注意力如何改变序列建模？

## 脉络

Transformer 使用注意力建立序列位置间的联系，便于并行训练。预训练语言模型沿理解和生成等方向扩展，多模态研究开始连接文本与图像。

## 关键节点

- **2017** · Transformer 架构在机器翻译任务中提出。
- **2018–2019** · BERT 与 GPT 系列展示不同的预训练目标和迁移方式。
- **2020–2022** · 规模研究、指令微调与人类偏好反馈推动语言模型应用。

## 对今天的启示

注意力提供上下文交互机制。自回归生成仍逐步输出，长上下文的计算与缓存成本值得单独分析。

## 自查与参考答案

1. 注意力与位置编码分别提供什么？

   <details><summary>参考答案</summary>

   注意力计算内容间的关联，位置编码补充序列顺序。

   </details>

2. BERT 与 GPT 的典型训练目标有何不同？

   <details><summary>参考答案</summary>

   BERT 原始模型使用掩码语言建模，GPT 使用自回归预测。

   </details>

3. 训练并行等于生成完全并行吗？

   <details><summary>参考答案</summary>

   不等于。自回归生成通常依赖前面已生成的 token。

   </details>

## 关联学习

- [02-Attention与QKV](../../01-基础知识/02-Attention与QKV.md)
- [05-长上下文与KV缓存](../../02-大模型架构/05-长上下文与KV缓存.md)
- [Transformer](../../09-论文精读/Transformer.md)

## 资料与许可

资料参考 [AI 史记开源社区](https://zsjunai.github.io/history-of-ai/)，经整理、改写并补充学习链接。改编内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。

[原书章节](https://zsjunai.github.io/history-of-ai/annals/09-transformer) · [延伸资料](https://arxiv.org/abs/1706.03762)
