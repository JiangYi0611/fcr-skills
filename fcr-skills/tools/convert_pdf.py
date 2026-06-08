import fitz
import sys
import os

def convert_pdf_to_md(pdf_path, md_path):
    print(f"Converting {pdf_path} to {md_path}...")
    doc = fitz.open(pdf_path)
    text = ""
    for i, page in enumerate(doc):
        text += f"## Page {i+1}\n\n"
        text += page.get_text() + "\n\n"
    
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print("Conversion completed successfully.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python convert_pdf.py <input.pdf> <output.md>")
        sys.exit(1)
    convert_pdf_to_md(sys.argv[1], sys.argv[2])
