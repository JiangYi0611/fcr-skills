---
name: export-word
description: 文书导出。将 fcr-review 生成的 Markdown 审查意见书转换为格式规范的 Word 文档（.docx），套用《中心意见书模版》。Keywords: 导出, Word, docx, 排版, 公文
---

# Skill: 文书导出 (export-word)

> 适用场景：将 Markdown 审查意见书转换为正式公文 Word 文件，交付政府机构。

## 一、输入格式契约

`tools/md2word.py` 对输入 Markdown 有以下格式约定，**fcr-review 的输出必须遵守**：

| Markdown 特征 | Word 效果 | 备注 |
|---------------|-----------|------|
| 文件前几行 | 标题行：居中、黑体 22pt（二号字） | 直至遇到正文行"公平竞争审查意见"为止 |
| `一、/二、/三、/四、` 开头 | 一级标题：黑体 16pt（三号字）、加粗、段间距 0.5 行 | 首行缩进 2 字符 |
| `（一）/（二）/（三）/（四）` 开头 | 二级标题：楷体 16pt、加粗 | 首行缩进 2 字符 |
| 普通正文段落 | 仿宋 16pt | 首行缩进 2 字符 |
| `**文本**` 包裹 | 加粗 | 用于关键字段名 |
| 行首 ≥4 个空格 | 右对齐（落款/日期） | 用于审查机关署名和日期 |

## 二、执行步骤

1. 确认待转换的 Markdown 文件路径（fcr-review 刚生成的审查意见书）
2. 根据审查结论选择模版：
   - 存在违规 → `中心意见书模版-有违反.docx`
   - 无违规 → `中心意见书模版-没有违反.docx`
3. 执行转换：
   ```bash
   python fcr-skills/tools/md2word.py <输入.md> <输出.docx> "<模版文件.docx>"
   ```

## 三、异常处理

- 模版文件不存在 → 确认项目根目录下模版文件路径
- `python-docx` 或 `docxcompose` 未安装 → `pip install python-docx docxcompose`

## 四、输出

告知用户："✅ 审查意见书已成功转换为 Word 格式，文件存放在: [输出的docx路径]。"
