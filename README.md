![GenAI Atlas — Generative AI Research Index](cover.svg)

# 生成式人工智能研究图谱

从一个研究问题出发，找到值得对照的论文、会议报告与开源实现。重点关注医学影像合成、纵向报告生成，以及扩散和流匹配方法如何迁移到这些任务。

[精读路线](guides/roadmap.md) · [2027 专题](guides/2027.md) · [复现清单](guides/reproduce.md) · [更新数据](CONTRIBUTING.md)

| 📄 [文献](guides/papers.md) | 🎤 [会议活动](guides/events.md) | 👥 [研究者](guides/people.md) | 🏛️ [实验室与团队](guides/labs.md) |
|:---:|:---:|:---:|:---:|
| **571** | **356** | **1,260** | **89** |

## 第一次来，从这里开始

想直接查论文，可以点击上方四类目录。想组合筛选，在仓库页面点击 **Code → Download ZIP**，解压后双击 **docs/index.html**。无需安装软件，搜索和统计均在浏览器本地运行。打开原文和仓库链接需要联网。

按 **/** 聚焦搜索框。试试输入 **BraTS**，勾选「含代码或项目」，或输入 **#604** 查看多中心医学影像教程及相关研究者。点击「统计」查看整个资料库的方向、来源和年份分布。

![网页预览](preview.png)

## 研究路线图

| 路线 | 从哪里读起 | 读完应能回答 |
|---|---|---|
| 01 · [脑 MRI 序列补全](guides/roadmap.md#mri) | [DiffM4RI](https://ieeexplore.ieee.org/document/11038944/) | 合成结果是否保留病灶边界？ |
| 02 · [纵向报告生成](guides/roadmap.md#reports) | [STRIVE](https://arxiv.org/abs/2608.24237) 与 [RACE](https://arxiv.org/abs/2612.19564) | 如何区分真实变化与历史报告照抄？ |
| 03 · [扩散与流匹配](guides/roadmap.md#flow) | [Flow Matching](https://arxiv.org/abs/2210.02747) 与 [NeurIPS 教程](https://neurips.cc/virtual/2024/tutorial/99531) | 如何公平比较推理速度和重建误差？ |
| 04 · [可控图像与视频](guides/roadmap.md#video) | [AAAI 2027 教程 TQ12](https://aaai.org/conference/aaai/aaai-27/tutorial-and-lab-forum/list/) | 减少跨帧漂移时，如何保留必要的变化？ |

## 从会议找团队

- **多中心 MRI** · 在网页查找 #604，沿 ISBI 教程找到 [Mingxia Liu 研究组](https://mingxia.web.unc.edu/)，再比较不同成像中心的数据协调方法。
- **医学世界模型** · 从 [AAAI 2027 MedWM](https://med-wm.github.io/aaai27-mwm/) 的受邀讲者与组织者开始。网页 #920 可跳转到相关人员。
- **高效生成** · 从 [KAIST BISPL 的录用公告](https://bispl-website.github.io/news/2026-12-17-eleven-papers-iclr-2027/) 查找 Jong Chul Ye，比较表示学习、特征损失和少步生成。

## 数据边界

本版来自 2026 年 12 月 21 日整理的六表工作簿。编号沿用原始调研记录。会议活动包括主会报告、教程、研讨会、挑战赛和部分议程汇总。人员含讲者、组织者与其他相关人员，同名记录可能存在歧义。团队数包含院系、企业团队及合作网络。方向按中英文关键词匹配，一篇文章可以命中多个方向。

链接代表原调研记录中的资源线索，不能保证持续有效或代码已复现。引用时请核对原文、正式出版信息、许可和数据申请要求。本仓库不分发论文全文、患者数据或原始工作簿。

导航思路参考 [AI-LLM-Learning-Roadmap](https://github.com/mad-forg/AI-LLM-Learning-Roadmap)。欢迎通过 Issue 提交带原文链接的更正。
