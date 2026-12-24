[![GenAI Atlas · 生成式 AI 研究图谱](cover.svg)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

<p align="center">
  <a href="https://fire-work-creator.github.io/Awesome-Generative-AI-Research/"><strong>打开研究图谱 ↗</strong></a>　·　
  <a href="https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library">搜索资源</a>　·　
  <a href="guides/roadmap.md">精读指南</a>　·　
  <a href="guides/2027.md">2027 专题</a>　·　
  <a href="README.en.md">English</a>
</p>

**GenAI Atlas** 收录生成式 AI 论文、会议活动与研究团队，重点关注医学影像合成、纵向报告生成，以及扩散模型和流匹配在这些任务中的应用。

<!-- counts -->
<p align="center"><a href="guides/papers.md"><strong>571</strong> 文献</a>　 · 　<a href="guides/events.md"><strong>356</strong> 会议活动</a>　 · 　<a href="guides/people.md"><strong>1,260</strong> 研究者</a>　 · 　<a href="guides/labs.md"><strong>89</strong> 实验室与团队</a></p>
<!-- /counts -->

[浏览七张研究图解 ↗](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#stats?chart=routes)

<a id="routes"></a>
## 四条精读路线

每个分图对应一条路线，沿箭头依次阅读。图中编号沿用调研记录，[精读指南](guides/roadmap.md)列出了完整的阅读顺序和实验建议。

![脑 MRI 补全、纵向报告、扩散与流匹配、可控图像与视频的论文阅读顺序](figures/routes.svg)

**[脑 MRI 序列补全](guides/roadmap.md#mri)**　整体相似度提高时，小病灶的边界还清晰吗？<br>
[DiffM4RI](https://ieeexplore.ieee.org/document/11038944/) 与 [D2Diff](https://github.com/sanuwanihewa/D2Diff)

**[纵向报告生成](guides/roadmap.md#reports)**　模型能否区分真实变化和历史报告中的旧结论？<br>
[STRIVE](https://arxiv.org/abs/2608.24237) 与 [RACE](https://arxiv.org/abs/2612.19564)

**[扩散与流匹配](guides/roadmap.md#flow)**　如何在同一设备上比较推理耗时和重建误差？<br>
[Flow Matching](https://arxiv.org/abs/2210.02747) 与 [LIST](https://github.com/Dugehude/LIST)

**[可控图像与视频](guides/roadmap.md#video)**　跨镜头时，哪些内容应保持一致，哪些需要变化？<br>
[FadeMem](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/915) 与 [MoviEdit](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/922)

<a id="search"></a>
## 从一个问题开始

- **找同一数据集上的方法**　[BraTS 论文](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?type=papers&q=BraTS) · [Longitudinal-MIMIC](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?q=Longitudinal-MIMIC)
- **挑一篇论文复现**　[同时含项目与数据链接的论文](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?type=papers&code=1&dataLink=1) · [复现记录模板](guides/reproduce.md)
- **按会议查找报告**　[MICCAI 活动](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?type=events&venue=MICCAI) · [AAAI 2027](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?year=2027&venue=AAAI)
- **认识一个研究组**　[多中心影像教程](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/604) → [Mingxia Liu](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/P0049) → [UNC 研究组](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/L046)

按 **/** 聚焦搜索框，输入 `#79` 可精确查找 [DiffM4RI](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/79)。复制地址栏链接可分享当前筛选，打开条目可复制单篇链接。**导出 CSV** 包含所有匹配记录，保留当前排序。收藏仅保存在当前浏览器。

<details>
<summary>查看网站预览与离线用法</summary>

[![GenAI Atlas 资源库界面](preview.png)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library)

下载仓库并解压，双击 <code>docs/index.html</code> 即可离线检索、查看统计和导出 CSV。访问原文、项目、数据集和研究组主页需要联网。

</details>

<a id="resources"></a>
## 代码与数据

<!-- resources -->
145 篇论文附有代码或项目链接，126 篇附有数据链接，**其中 81 篇两者都有**。
<!-- /resources -->

[代码与数据对照表](guides/resources.md)保留原表代码状态，区分官方实现、推理演示、部分工具及待发布项目。开始复现前，先确认仓库版本、模型权重和数据使用条件。

![按项目和数据链接的有无将文献划分为四个互斥组，列出篇数和占比](figures/resources.svg)

- **脑 MRI 补全**　[DiffM4RI](https://github.com/27yw/DiffM4RI) · [D2Diff](https://github.com/sanuwanihewa/D2Diff)　核对 BraTS 版本、缺失序列、患者划分。
- **定量 MRI**　[FlowQmap](https://github.com/shiran-yu/FlowQmap)　核对样例、权重的访问条件和预处理代码。
- **纵向报告**　[STRIVE](https://github.com/ku-milab/STRIVE)　核对同一患者的影像配对、历史报告和时间顺序。
- **少步采样**　[LIST](https://github.com/Dugehude/LIST)　核对退化算子、网络调用次数和实测耗时。

<a id="overview"></a>
## 数据概览

### 哪些方向能找到项目？

![不同方向的论文总数与其中带代码或项目链接的篇数](figures/topics.svg)

按题名、中文要点与主题匹配关键词，同一篇论文可属于多个方向。网站全文检索还覆盖作者、机构、数据集等字段。[在线查看图表和下载 SVG](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#stats)

<details>
<summary><strong>按年份比较文献和会议活动</strong></summary>

![各年文献与会议活动收录量，2022 年及以前合并统计](figures/years.svg)

会议活动包括主会报告、教程、研讨会、挑战赛及部分议程汇总。2027 年是定向增补，柱高只表示本库收录量。

</details>

<details>
<summary><strong>按会议比较文献和活动</strong></summary>

![十个会议系列的收录量，左侧为文献，右侧为会议活动，两侧的长度使用相同比例](figures/venues.svg)

按来源中的会议简称合并不同届次，期刊与预印本不计入。图中零值表示本库未收录对应记录。

</details>

<a id="network"></a>
## 从会议追踪团队

在专题页打开「相关条目」，可以从会议报告找到研究者，再查看研究组主页。参与者包括讲者、组织者和共同作者，同名人员需对照机构及会议主页确认。

[NeurIPS 2025 · SPIGM](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/567) 同时关联 [Arash Vahdat](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/P0010) 和 [Heli Ben-Hamu](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/P0066)。沿两侧的连线，可继续查看 [CVPR 扩散加速教程](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/803) 与 [NeurIPS 流匹配教程](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/624)。

![SPIGM 关联的研究者、会议与 NVIDIA GenAIR 和 Meta FAIR 团队](figures/network.svg)

图中团队　[Meta FAIR](https://github.com/facebookresearch/flow_matching)　·　[NVIDIA · GenAIR](https://research.nvidia.com/labs/genair/)

其他研究组　[UNC · Mingxia Liu](https://mingxia.web.unc.edu/)　·　[CUHK · AIM](https://github.com/CUHK-AIM-Group)　·　[KAIST · BISPL](https://bispl-website.github.io/)

<a id="study"></a>
## 选题示例：模型能识别病情变化吗？

[STRIVE](https://arxiv.org/abs/2608.24237) 与 [RACE](https://arxiv.org/abs/2612.19564) 都提及 Longitudinal-MIMIC。先核对纳入标准和配对规则，再用相同模型、相同检查记录做三组对照。**下图为实验设计，尚未运行。**

![A 仅输入当前胸片，B 增加历史胸片，C 再加入既往报告](figures/experiment.svg)

- **B 与 A 比较**　加入历史胸片后，新增、消退、稳定三类变化的精确率和召回率各提高多少？
- **C 与 B 比较**　加入既往报告后，模型是否更容易把已经消退的异常写进当前报告？
- **共同控制**　按患者划分样本，保持时间顺序，当前报告仅用于评价。

## 数据来源与维护

调研工作簿整理于 2026 年 12 月 21 日。团队条目包括院系、企业团队及合作网络。收录链接可能变动，引用前请核对原文、正式出版信息与许可。仓库不分发论文全文、患者数据或原始工作簿。

[维护指南](CONTRIBUTING.md) · [提交更正](https://github.com/Fire-work-creator/Awesome-Generative-AI-Research/issues) · 导航思路参考 [AI-LLM-Learning-Roadmap](https://github.com/mad-forg/AI-LLM-Learning-Roadmap)。
