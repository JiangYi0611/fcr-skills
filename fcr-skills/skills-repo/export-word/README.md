# export-word

文书导出 Skill。将 fcr-review 生成的 Markdown 审查意见书转换为格式规范的 Word 文档（.docx），套用《中心意见书模版》。

## 流程

```
审查意见书.md → md2word.py → 审查意见书.docx（套用模版）
```

## 使用

```
导出 Word
```

## 执行

```bash
python fcr-skills/tools/md2word.py <输入.md> <输出.docx> <模版.docx>
```

模版需用户自行准备（不随仓库分发）：
- 存在违规 → 使用含违规项格式的 Word 模版
- 无违规 → 使用无违规项格式的 Word 模版

## Markdown 格式约定

md2word.py 对输入 Markdown 有以下格式要求：

| Markdown 特征 | Word 效果 |
|---------------|-----------|
| 文件前几行 | 标题行：居中、黑体 22pt |
| `一、/二、/三、/四、` 开头 | 一级标题：黑体 16pt、加粗 |
| `（一）/（二）/（三）/（四）` 开头 | 二级标题：楷体 16pt、加粗 |
| 普通段落 | 仿宋 16pt、首行缩进 2 字符 |
| `**文本**` 包裹 | 加粗 |
| 行首 ≥ 4 个空格 | 右对齐（落款） |

## 依赖

```bash
pip install python-docx
```
