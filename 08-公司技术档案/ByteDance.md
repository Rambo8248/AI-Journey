# ByteDance · 技术档案

研究主题 视觉语言与生成媒体  
整理日期 2026-12-26  
资料范围 以所列公开报告和官方资料为准，版本变化需重新核对。

## 核心技术

Seed1.5-VL 报告覆盖视觉语言模型的数据构造、模型设计与多阶段训练，涉及图像和视频理解。

## 训练与系统设计

Seedance 技术报告介绍视频生成中的数据筛选与描述构建。Seed 产品组合还包含图像、音频等方向，能力随版本变化。

## 深入理解 · 理解与生成的评价

视觉语言理解关注图像、视频和文字的关联。视频生成还需维持跨帧运动与主体一致性。两者的数据标注和评价标准存在差异。

### 延伸自查

生成画面清晰就代表动作合理吗？

<details><summary>参考答案</summary>

不代表。需要单独检查时间连续性、物理合理性和提示遵循。

</details>

[相关原始资料](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)

## 证据与边界

论文中的基准成绩取决于数据与评测设置。视频的时间一致性和物理合理性需要独立检查。

## 学习任务

比较视频理解与视频生成对训练样本和评价指标的不同要求。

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

- [Seed1.5-VL](https://arxiv.org/abs/2505.07062)
- [Seedance 报告介绍](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
- [Seed 模型目录](https://seed.bytedance.com/en/seed_model_portfolio)
