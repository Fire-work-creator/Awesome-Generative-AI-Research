# 从论文到复现
[首页](../README.md) · [精读路线](roadmap.md)

网页选择「文献」并勾选「含代码或项目」，可定位原表记录的资源地址。以下项目适合作为起点。

| 方向 | 仓库 | 先检查 |
|---|---|---|
| 缺失模态 | [DiffM4RI](https://github.com/27yw/DiffM4RI)、[D2Diff](https://github.com/sanuwanihewa/D2Diff) | BraTS 年份、输入序列、模态掩码及任务是否一致 |
| 定量 MRI | [FlowQmap](https://github.com/shiran-yu/FlowQmap) | 样例和权重需申请，核对预处理代码的发布情况 |
| 纵向胸片 | [STRIVE](https://github.com/ku-milab/STRIVE) | [MIMIC-CXR](https://physionet.org/content/mimic-cxr/2.1.0/) 的凭据及协议、时间配对规则 |
| 扩散逆问题 | [LIST](https://github.com/Dugehude/LIST) | 退化算子、时间步及网络调用次数 |

## 复现记录模板

- [ ] 原文编号、版本、仓库地址与提交号
- [ ] 许可、数据访问条件、纳入排除标准
- [ ] 患者或样本级划分、随机种子和预处理
- [ ] 环境、硬件、输入尺寸、批量和模型权重
- [ ] 论文指标、实际指标、对照组和失败案例
- [ ] 复核差异，注明是否已独立复现

请勿将受限数据、访问令牌或可识别的个体信息提交到仓库。
