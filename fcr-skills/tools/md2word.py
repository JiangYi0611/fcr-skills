import os
import sys
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

def set_font(run, font_name, size_pt):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(size_pt)

def convert_md_to_word(md_file, docx_file, template=None):
    if not template or not os.path.exists(template):
        print("Error: A valid Word template is required for this specific formatting.")
        sys.exit(1)

    doc = Document(template)
    
    # 找到内容开始的位置（通过寻找全篇第一个包含“《”的段落，这是正文标题的标志）
    content_start_idx = -1
    for i, p in enumerate(doc.paragraphs):
        if "《" in p.text:
            content_start_idx = i
            break
            
    # 保留封面（content_start_idx 之前的段落），清空正文及之后的所有占位内容
    if content_start_idx != -1:
        for p in doc.paragraphs[content_start_idx:]:
            p._element.getparent().remove(p._element)

    from docx.enum.text import WD_ALIGN_PARAGRAPH
    import re

    print("Appending new content with precise styling...")
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    def append_text_with_bold(p, text_content, font_name, size_pt):
        parts = re.split(r'(\*\*.*?\*\*)', text_content)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                run = p.add_run(part[2:-2])
                set_font(run, font_name, size_pt)
                run.bold = True
            elif part:
                run = p.add_run(part)
                set_font(run, font_name, size_pt)

    is_first_lines = True
    for line in lines:
        raw_text = line.rstrip('\n\r')
        text = raw_text.strip()
        if not text:
            doc.add_paragraph()
            continue

        p = doc.add_paragraph()
        
        # 处理落款（尾巴）：如果包含大量前导空格，则右对齐
        if len(raw_text) - len(raw_text.lstrip()) > 4:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            append_text_with_bold(p, text, '仿宋_GB2312', 16)
            continue

        # 标题处理：全部居中，22号（二号字），黑体/小标宋
        if is_first_lines:
            run = p.add_run(text)
            set_font(run, '黑体', 22)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if text == "公平竞争审查意见":
                is_first_lines = False # 标题部分结束
            continue

        # 正文及各级标题：全部强制首行缩进2字符（32pt）
        p.paragraph_format.first_line_indent = Pt(32)

        # 汉字标题用黑体，正文用仿宋_GB2312
        if text.startswith("一、") or text.startswith("二、") or text.startswith("三、") or text.startswith("四、"):
            append_text_with_bold(p, text, '黑体', 16)
            for r in p.runs: r.bold = True
            # 段前段后间距0.5行 (对于16pt的3号字，0.5行大约是8pt)
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(8)
        elif text.startswith("（一）") or text.startswith("（二）") or text.startswith("（三）") or text.startswith("（四）"):
            append_text_with_bold(p, text, '楷体_GB2312', 16)
            for r in p.runs: r.bold = True
        else:
            append_text_with_bold(p, text, '仿宋_GB2312', 16)

    try:
        doc.save(docx_file)
        print(f"Success! File saved to {docx_file}")
    except Exception as e:
        print(f"Error saving docx: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python md2word.py <input.md> <output.docx> [template.docx]")
        sys.exit(1)
        
    input_md = sys.argv[1]
    output_docx = sys.argv[2]
    template = sys.argv[3] if len(sys.argv) > 3 else None
    
    if not os.path.exists(input_md):
        print(f"Error: Input file {input_md} does not exist.")
        sys.exit(1)
        
    convert_md_to_word(input_md, output_docx, template)
