[![GenAI Atlas — Generative AI Research Index](cover.svg)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

# 生成式人工智能研究图谱

**[打开在线研究图谱 ↗](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)** · [直接搜索文献与研究者](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library)

从一个研究问题出发，找到值得对照的论文、会议报告与开源实现。重点关注医学影像合成、纵向报告生成，以及扩散和流匹配方法如何迁移到这些任务。

[代码与数据对照表](guides/resources.md) · [精读路线](guides/roadmap.md) · [2027 专题](guides/2027.md) · [复现清单](guides/reproduce.md) · [更新数据](CONTRIBUTING.md)

| 📄 [文献](guides/papers.md) | 🎤 [会议活动](guides/events.md) | 👥 [研究者](guides/people.md) | 🏛️ [实验室与团队](guides/labs.md) |
|:---:|:---:|:---:|:---:|
| **571** | **356** | **1,260** | **89** |

[精读路线图](#routes) · [文献分布](#overview) · [会议与团队](#network) · [复现资源](#resources) · [实验设计](#study) · [在线检索](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library)

**准备复现？** [查看同时有代码或项目链接和数据链接的 81 篇文献](guides/resources.md)。在[在线检索页](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library)选择「文献」，勾选「含代码或项目」和「含数据链接」，再按原表代码状态缩小范围。导出 CSV 会保留全部匹配项和当前排序。项目链接不代表代码已发布。

<a id="routes"></a>
## 从哪一篇开始读？

每行是一条独立的阅读路径。横向读，先理解任务，再比较方法。图中的编号对应论文库和会议索引，网页输入 `#79` 可直接找到 DiffM4RI。

![四条阅读路线，从 MRI 序列补全、报告生成、扩散与流匹配到可控视频，每条串联三篇论文](figures/routes.svg)

| 路线 | 从哪里读起 | 读完应能回答 |
|---|---|---|
| 01 · [脑 MRI 序列补全](guides/roadmap.md#mri) | [DiffM4RI](https://ieeexplore.ieee.org/document/11038944/) | 合成结果是否保留病灶边界？ |
| 02 · [纵向报告生成](guides/roadmap.md#reports) | [STRIVE](https://arxiv.org/abs/2608.24237) 与 [RACE](https://arxiv.org/abs/2612.19564) | 如何区分真实变化与历史报告照抄？ |
| 03 · [扩散与流匹配](guides/roadmap.md#flow) | [Flow Matching](https://arxiv.org/abs/2210.02747) 与 [NeurIPS 教程](https://neurips.cc/virtual/2024/tutorial/99531) | 如何公平比较推理速度和重建误差？ |
| 04 · [可控图像与视频](guides/roadmap.md#video) | [AAAI 2027 教程 TQ12](https://aaai.org/conference/aaai/aaai-27/tutorial-and-lab-forum/list/) | 减少跨帧漂移时，如何保留必要的变化？ |

<a id="overview"></a>
## 这批文献覆盖了什么？

**2024–2026 年共收录 493 篇文献，占 571 篇的 86.3%。** 2025 年的会议活动特别集中，包含拆分整理的教程、研讨会和报告。2027 年仍是定向增补，柱高只反映本库收录量。

![年度分组柱状图。2025 年收录 226 篇文献、229 项活动，2026 年收录 172 篇文献、69 项活动](figures/years.svg)

### 哪些方向能直接找到项目？

扩散模型相关的 235 篇文献中，66 篇附有代码或项目入口。多模态与跨模态方向有 54 篇提供入口。想找可以动手验证的工作，可以先从这两组开始。

![方向分布和项目链接数量。扩散模型 235 篇、医学与临床 232 篇、多模态与跨模态 135 篇](figures/topics.svg)

> 按文献题名、中文要点与主题中的中英文关键词匹配。同一篇论文可同时属于多个方向。右侧数字是左侧文献的子集。网页全文检索还覆盖作者、机构和数据集等字段，结果可能更多。

<a id="network"></a>
## 找论文、听报告，分别看哪些会议？

想找医学影像方法，可以先看 **ISBI 的 86 篇论文**。想顺着议程找报告人，可以先看 **MICCAI 的 98 项活动**。AAAI 的 100 项活动也包含通用人工智能议题，适合跨方向检索。

![十个会议系列按文献与活动总量排序，绿色为文献，蓝色为活动。AAAI 共 144 条，MICCAI 共 132 条，ISBI 共 102 条](figures/venues.svg)

按来源字段中的会议简称合并不同届次。图中 0 表示当前目录没有对应记录。期刊和预印本来源未列入本图。

### 从一场报告找到一条研究线索

![四条关联示例，ISBI 与 Mingxia Liu 研究组、MICCAI 与 AIM Group、CVPR 与 GenAIR、ICLR 与 BISPL](figures/network.svg)

| 公开入口 | 可以带着什么问题去看？ |
|---|---|
| [UNC · Mingxia Liu 研究组](https://mingxia.web.unc.edu/) | 不同中心的扫描差异，会不会改变模型对病灶的判断？ |
| [香港中文大学 · AIM Group](https://github.com/CUHK-AIM-Group) | 能否用下游分割结果，检查生成模型是否保留了细小结构？ |
| [NVIDIA · GenAIR](https://research.nvidia.com/labs/genair/) | 减少采样步骤后，速度提升和细节损失分别有多大？ |
| [KAIST · BISPL](https://bispl-website.github.io/news/2026-12-17-eleven-papers-iclr-2027/) | 表示空间、特征损失和噪声优化分别影响哪些阶段？ |

前三行由专题追踪关联人员，最后一行由论文作者追踪实验室。关联人员可能是讲者、组织者或共同作者。

<a id="resources"></a>
## 哪些论文可以开始复现？

**145 篇有代码或项目链接，126 篇有数据链接，其中 81 篇两者都有。** 优先检查这 81 篇的环境说明、权重与数据使用条件。未收录链接的条目仍可能有公开资源。

![571 篇文献的资源覆盖。两类链接都有 81 篇，仅代码或项目 64 篇，仅数据 45 篇，均未收录 381 篇](figures/resources.svg)

| 任务 | 可直接查看的实现 | 复现前最先核对 |
|---|---|---|
| 脑 MRI 补全 | [DiffM4RI](https://github.com/27yw/DiffM4RI) · [D2Diff](https://github.com/sanuwanihewa/D2Diff) | BraTS 版本、缺失序列与患者划分 |
| 定量 MRI | [FlowQmap](https://github.com/shiran-yu/FlowQmap) | 样例、权重的访问条件和预处理代码 |
| 纵向报告 | [STRIVE](https://github.com/ku-milab/STRIVE) | 同一患者的影像配对、历史报告和时间顺序 |
| 少步采样 | [LIST](https://github.com/Dugehude/LIST) | 退化算子、网络调用次数和实测耗时 |

<a id="study"></a>
## 选题示例 · 模型能否识别病情变化？

[STRIVE](https://arxiv.org/abs/2608.24237) 和 [RACE](https://arxiv.org/abs/2612.19564) 都提到 Longitudinal-MIMIC。可以先核对两篇论文的配对规则，再设计下面的三组实验。**图中是建议方案，尚未运行。**

![纵向报告生成对照实验。A 只看当前胸片，B 增加历史胸片，C 再加既往报告，逐步检查无依据的比较、变化识别和历史照抄](figures/experiment.svg)

- **B 对 A**　加入历史胸片后，新增、消退和稳定三类变化的召回率各提高多少？
- **C 对 B**　加入既往报告后，是否更容易把已经消退的异常写进当前报告？
- **共同控制**　按患者划分数据，三组用同一批检查和同一模型。当前报告仅用于评价，分别记录三类变化的精确率与召回率。

相关专题包括 [AAAI 2027 医学世界模型研讨会](https://med-wm.github.io/aaai27-mwm/) 与 [2027 会议精读笔记](guides/2027.md)。

<a id="search"></a>
## 交互式检索预览

[点击打开在线检索页](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library)，可组合筛选、查看统计和导出 CSV。无需安装软件，搜索和统计均在浏览器本地运行。打开原文和仓库链接需要联网。

按 **/** 聚焦搜索框。试试输入 **BraTS**，勾选「含代码或项目」，或输入 **#604** 查看多中心医学影像教程及相关研究者。点击「统计」查看整个资料库的方向、来源和年份分布。

[![网页预览](preview.png)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

## 数据边界

本版来自 2026 年 12 月 21 日整理的六表工作簿。编号沿用原始调研记录。会议活动包括主会报告、教程、研讨会、挑战赛和部分议程汇总。人员含讲者、组织者与其他相关人员，同名记录可能存在歧义。团队数包含院系、企业团队及合作网络。方向按中英文关键词匹配，一篇文章可以命中多个方向。

链接代表原调研记录中的资源线索，不能保证持续有效或代码已复现。引用时请核对原文、正式出版信息、许可和数据申请要求。本仓库不分发论文全文、患者数据或原始工作簿。

导航思路参考 [AI-LLM-Learning-Roadmap](https://github.com/mad-forg/AI-LLM-Learning-Roadmap)。欢迎通过 Issue 提交带原文链接的更正。
