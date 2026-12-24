# 维护 GenAI Atlas

[中文首页](README.md) · [English](README.en.md) · [在线图谱](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

## 报告更正

[提交 Issue](https://github.com/Fire-work-creator/Awesome-Generative-AI-Research/issues)，注明条目编号、需要更正的字段和可核验的公开来源。建议新增论文时，请附题名、年份及正式出版页或预印本链接。请勿上传工作簿、患者数据、受限地址、凭据或私人联系方式。

## 项目结构

| 位置 | 用途 |
|---|---|
| `docs/index.html`、`docs/style.css` | GitHub Pages 页面结构与响应式样式 |
| `docs/catalog.js` | 从调研表提取的公开记录 |
| `docs/model.js` | 搜索、排序、关联索引、阅读路线和 CSV 导出 |
| `docs/app.js` | 界面、筛选链接、收藏及详情导航 |
| `guides/` | 论文、活动、研究者、团队、双链接清单及手写精读笔记 |
| `scripts/brand.py` | 页首标识、封面和阅读路线图标 |
| `scripts/figures.py` | 从公开目录生成七张 SVG，其中四张统计图同步到 `docs/figures/` |
| `scripts/refresh.py` | 重绘封面、图标和科研图，刷新中英文 README 中的计数区块 |

打开 `docs/index.html` 即可使用，不依赖框架、网络字体或远程数据库。GitHub Pages 从 `main` 分支的 `/docs` 发布。调整界面时可用下列命令本地预览。

~~~sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
~~~

## 更新数据

数据维护者使用 Python 3.10+ 标准库。仅在更新原表时运行第一条命令，工作簿保存在仓库外。

~~~sh
python3 scripts/build.py "路径/总表.xlsx"
python3 scripts/refresh.py
python3 scripts/check.py
node --check docs/app.js
node scripts/check-search.cjs
git diff --stat
~~~

构建脚本读取「文献与专题」「研究者名录」「实验室与团队」「重点研究者」「人员来源」「2027研究者与团队」。保持表名、原列顺序和稳定编号。文献表前两行为标题和表头，其他表第一行为表头。链接须在单元格中以完整网址保存。

- 1–927 号沿用原分类。新增记录在 M 列填写「文献」或「会议活动」。年份取 G 列或 F 列中的首个四位年份。
- K 列保留代码状态，空值表示未填写。J、L 列分别提供数据和代码或项目链接。双链接清单只统计这两列均有可收录网址的文献。发布前检查 K 列有无内部备注。
- 研究者使用唯一人员号，团队按行分配 L 编号。请在末尾追加团队，避免历史链接指向错误对象。活动按来源中的编号或同年完整题名后缀关联。姓名相同的人员须核对机构与主页。
- `docs/catalog.js` 以及 `guides/` 下的 papers、events、people、labs、resources 由构建脚本生成。维护原表后重新生成这些文件。检查原表日期、精选例子及预览截图是否仍然适用。

## 发布前检查

推送和拉取请求会运行只读检查，核对索引、编号、关联、图表和 README 计数，并用 Node.js 检验查询逻辑。这些检查不访问外部论文页面，也不判定代码能否运行。

1. 在桌面和手机宽度下检查首页、菜单和深色模式。检索 `#79` 和 `#604`，沿「相关条目」从活动进入研究者与团队。
2. 筛选「代码与数据」，核对导出 CSV 的记录数和排序。收藏一条记录并刷新，确认可以从「我的收藏」打开。
3. 检查图表标签、单栏缩放、数字来源和 SVG 下载。图表采用白底、黑字、Arial 英文字体和柔和蓝红配色。
4. 审阅版本差异，排除内部笔记、受限链接与未授权信息。原表的公开字段筛查不能替代人工复核。
