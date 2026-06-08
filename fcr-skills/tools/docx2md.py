import sys
import os
from docx import Document

def convert_docx_to_md(docx_path, md_path):
    print(f"Converting {docx_path} to {md_path}...")
    doc = Document(docx_path)
    lines = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            lines.append("")
            continue

        # 标题检测
        if para.style.name.startswith("Heading"):
            level = int(para.style.name.split()[-1]) if para.style.name.split()[-1].isdigit() else 1
            lines.append(f"{'#' * level} {text}")
        else:
            lines.append(text)

    with open(md_path, 'w', encoding='utf-8') as f:
        f.write("\n\n".join(lines))
    print(f"Success! File saved to {md_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python docx2md.py <input.docx> <output.md>")
        sys.exit(1)
    convert_docx_to_md(sys.argv[1], sys.argv[2])
