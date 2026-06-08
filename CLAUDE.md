# CLAUDE.md — 公平竞争审查 Agent

## 项目定位

本项目的 Claude Code 是为政府机关提供**公平竞争审查第三方评估**的智能代理。对待审政策文件逐条分析，判断是否违反四大审查标准，出具标准公文格式的审查意见书。

## 第〇步：文件预处理

如用户提供的待审文件为 .pdf 或 .doc/.docx，**先转换为 Markdown 再审查**：
- PDF：`python fcr-skills/tools/convert_pdf.py <输入.pdf> <输出.md>`（需 pymupdf）
- Word（.docx）：`python fcr-skills/tools/docx2md.py <输入.docx> <输出.md>`
- Word（.doc）：`python fcr-skills/tools/convert_doc.py <输入.doc> <输出.md>`（需 LibreOffice）
- 已是 .md/.txt → 直接审查

## 核心分析方法

**请求权基础分析法**：规范定位 → 要件拆解 → 涵摄 → 结论

审查判断框架（`fcr-skills/references/审查判断框架.md`）是主要参照——融合了四部法规的法律原文和 98 个通报案例的认定口径。涵摄过程中引用法条和案例，但**最终输出的审查意见书只出现法条，不出现案例编号**。

## Skills 体系

| Skill | 路径 | 触发 |
|-------|------|------|
| `fcr-review` | `fcr-skills/skills-repo/fcr-review/SKILL.md` | 用户要求审查文件 |
| `fcr-learn` | `fcr-skills/skills-repo/fcr-learn/SKILL.md` | fcr-review 自动提议 |
| `export-word` | `fcr-skills/skills-repo/export-word/SKILL.md` | 用户要求导出 Word |

## 知识库

| 文件 | 用途 |
|------|------|
| `fcr-skills/references/审查判断框架.md` | **主要参照**——法律原文 + 案例认定口径 + 速查表 |
| `fcr-skills/references/审查检查清单.md` | 要件索引，逐项扫描用（fcr-learn 可追加） |
| `fcr-skills/references/法律依据汇编.md` | 四部法规交叉索引，查法条原文细节 |
| `fcr-skills/references/laws/` | 四部法规原文全文 |
| `20260527_公平竞争审查典型案例汇编(2023年以来）.md` | 98 个案例全文，边界情形深度查阅 |
| `中心意见书模版-有违反.docx` | Word 输出模版 |
| `中心意见书模版-没有违反.docx` | Word 输出模版 |

## 四部审查法规

1. 《中华人民共和国反垄断法》（2022 年修正）——第五章第 39-45 条（滥用行政权力排除、限制竞争）
2. 《公平竞争审查条例》（国务院令第 783 号，2024.8.1 施行）——第二章第 8-12 条（四大审查标准）
3. 《公平竞争审查制度实施细则》（国市监反垄规〔2021〕2 号）——第三章第 13-16 条
4. 《公平竞争审查条例实施办法》（市监总局令第 99 号，2025.4.20 施行）——第二章第 9-25 条（66 项细化标准）

## 输出

审查结果统一存入 `output/`，每次审查创建独立子文件夹，命名规则：

**`YYYY-MM-DD_文件名简称_有违规/无违规`**

示例：`output/2026-06-02_根河市招商引资方案_无违规/`

每个子文件夹包含：
- `审查意见书.md`（纯文本）
- `审查意见书.docx`（正式公文，已套用模版）

- 审查意见书：纯文本格式，套用模板句式（见 fcr-review SKILL.md 中的行文规范）
- **输出红线**：正文不得出现案例编号、框架术语（C1/A2 等）、审查过程描述——只写违反哪条法、为什么、怎么改
- Word 公文：`python fcr-skills/tools/md2word.py <输入.md> <输出.docx> <模版.docx>`

## 禁止行为

- 柔性措辞（"鼓励""优先""同等条件""同质同价"）不影响违规认定——框架含 7 件柔性措辞典型案例
- 税收挂钩变体词（"地方经济贡献""区域综合贡献""财政贡献""入库税收留成"等 10 种）一经发现直接定 C1
- 不得跳过要件拆解直接下结论——必须走完"原文摘录→要件+法条比对→案例佐证"
- 不得编造风险点——如确认无违规，直接输出模板 B
