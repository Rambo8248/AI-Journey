# NVIDIA · 技术档案

研究主题 算力平台与机器人模型  
整理日期 2026-12-26  
资料范围 以所列公开报告和官方资料为准，版本变化需重新核对。

## 核心技术

CUDA 和 GPU 软件栈为训练与推理提供算子和运行环境。TensorRT-LLM 等工具面向推理优化，具体收益依模型和设备而异。

## 训练与系统设计

GR00T 面向人形机器人研究，结合视觉语言信息与动作生成。研究模型的演示需结合真实任务成功率评价。

## 深入理解 · 软硬件性能分析

GPU 计算单元、显存带宽和设备间互连共同影响系统性能。推理服务的 prefill 和 decode 常有不同瓶颈，需分别测量。

### 延伸自查

如何定位瓶颈？

<details><summary>参考答案</summary>

记录计算利用率、带宽、显存与通信时间，并改变批量和序列长度做对照。

</details>

[相关原始资料](https://github.com/NVIDIA/TensorRT-LLM)

## 证据与边界

硬件峰值算力不能直接等同端到端吞吐。通信、内存带宽和调度均可能成为瓶颈。

## 学习任务

分别为 prefill 和 decode 记录吞吐、显存和延迟。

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

- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
- [GR00T 仓库](https://github.com/NVIDIA/Isaac-GR00T)
