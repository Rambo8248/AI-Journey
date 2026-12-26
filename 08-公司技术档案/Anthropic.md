# Anthropic · 技术档案

研究主题 对齐研究与工具型智能体  
整理日期 2026-12-26  
资料范围 以所列公开报告和官方资料为准，版本变化需重新核对。

## 核心技术

Constitutional AI 使用书面原则指导自我批评与修订，再利用 AI 反馈构造偏好信号。其研究并不等于每个 Claude 版本的完整训练配方。

## 训练与系统设计

智能体工程文章区分固定工作流与动态工具使用，建议从简单可组合的模式开始，依据任务增加复杂度。

## 深入理解 · 原则与反馈

Constitutional AI 的研究先用原则引导自我批评和修订，再使用 AI 偏好反馈进行强化学习。工具系统还需外部权限和任务状态控制。

### 延伸自查

原则越详细就一定越好吗？

<details><summary>参考答案</summary>

细化原则可能改善特定行为，同时需要检查规则冲突和正常任务表现。

</details>

[相关原始资料](https://www.anthropic.com/research/specific-versus-general-principles-for-constitutional-ai)

## 证据与边界

模型反馈可能继承评价偏差。公开原则和产品说明无法替代独立安全评估。

## 学习任务

设计一个固定检索流程与动态智能体，比较可预测性和灵活性。

## 自查与参考答案

1. 如何判断一项技术确实用于该公司的某个模型？

   <details><summary>参考答案</summary>

   查找对应版本的官方报告或代码，并核对章节、发布时间和实验设置。

   </details>

2. 如何验证性能改进来自所述技术？

   <details><summary>参考答案</summary>

   优先查找控制其他变量的消融实验，同时比较成本、质量和测试分布。

   </details>

## 原始资料

- [Constitutional AI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
- [智能体工程](https://www.anthropic.com/research/building-effective-agents)
