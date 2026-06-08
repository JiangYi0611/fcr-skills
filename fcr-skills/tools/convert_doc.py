"""Convert .doc/.docx to Markdown via LibreOffice + python-docx. Handles Chinese paths via temp dir."""
import subprocess
import sys
import os
import shutil
import tempfile

LIBREOFFICE_PATHS = [
    r'C:\Program Files\LibreOffice\program\soffice.exe',
    r'C:\Program Files (x86)\LibreOffice\program\soffice.exe',
]

def find_libreoffice():
    for p in LIBREOFFICE_PATHS:
        if os.path.exists(p):
            return p
    return None

def convert_to_md(input_path, output_path):
    ext = os.path.splitext(input_path)[1].lower()

    if ext == '.doc':
        soffice = find_libreoffice()
        if not soffice:
            raise RuntimeError(
                "处理 .doc 文件需要 LibreOffice。\n"
                "  方法一（推荐）：winget install TheDocumentFoundation.LibreOffice\n"
                "  方法二：用 Word/WPS 打开文件，另存为 .docx 格式，然后用 docx2md.py 转换\n"
                "  方法三：访问 https://www.libreoffice.org 下载安装包"
            )

        # Use temp dir to avoid Chinese path encoding issues
        with tempfile.TemporaryDirectory() as tmp:
            simple_doc = os.path.join(tmp, 'input.doc')
            simple_docx = os.path.join(tmp, 'input.docx')
            shutil.copy2(input_path, simple_doc)

            print("Converting .doc to .docx via LibreOffice (headless)...")
            subprocess.run(
                [soffice, '--headless', '--convert-to', 'docx', '--outdir', tmp, simple_doc],
                check=True, capture_output=True, text=True
            )

            # Step 2: .docx -> .md via existing docx2md
            tool_dir = os.path.dirname(os.path.abspath(__file__))
            docx2md = os.path.join(tool_dir, 'docx2md.py')
            subprocess.run([sys.executable, docx2md, simple_docx, output_path], check=True)

    elif ext == '.docx':
        tool_dir = os.path.dirname(os.path.abspath(__file__))
        docx2md = os.path.join(tool_dir, 'docx2md.py')
        subprocess.run([sys.executable, docx2md, input_path, output_path], check=True)

    else:
        print(f"Unsupported format: {ext}. Use .doc or .docx files.")
        sys.exit(1)

    print(f"Done: {output_path} ({os.path.getsize(output_path)} bytes)")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python convert_doc.py <input.doc/.docx> <output.md>")
        sys.exit(1)
    convert_to_md(sys.argv[1], sys.argv[2])
