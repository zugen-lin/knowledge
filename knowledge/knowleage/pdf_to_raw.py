#!/usr/bin/env python3
"""
PDF to Markdown 转换脚本
用法: python pdf_to_raw.py <pdf文件路径>
      或者将PDF拖拽到此脚本上（Windows）
功能: 提取PDF中的文本，生成同名的.md文件，保存到 raw/ 目录下
"""

import sys
import os
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("❌ 缺少 pdfplumber 库，请先运行: pip install pdfplumber")
    sys.exit(1)

def pdf_to_markdown(pdf_path):
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        print(f"❌ 文件不存在: {pdf_path}")
        return False
    
    # 提取文本
    print(f"📄 正在读取: {pdf_path.name}")
    try:
        with pdfplumber.open(pdf_path) as pdf:
            full_text = []
            for i, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    full_text.append(f"<!-- 第 {i} 页 -->\n{text}\n")
                else:
                    full_text.append(f"<!-- 第 {i} 页 - 无文本（可能是扫描件） -->\n")
        extracted_text = "\n".join(full_text)
    except Exception as e:
        print(f"❌ 读取PDF失败: {e}")
        return False
    
    if not extracted_text.strip():
        print("⚠️ 未提取到任何文本，可能是扫描版PDF。请使用OCR工具。")
        return False
    
    # 确定输出路径: raw/同名.md
    raw_dir = Path("raw")
    raw_dir.mkdir(exist_ok=True)  # 确保 raw 文件夹存在
    md_filename = pdf_path.stem + ".md"
    output_path = raw_dir / md_filename
    
    # 写入 markdown 文件
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# {pdf_path.stem}\n\n")
        f.write("> 此文件由 PDF 自动转换而来，原始 PDF 位于: ")
        f.write(f"`{pdf_path.absolute()}`\n\n")
        f.write("---\n\n")
        f.write(extracted_text)
    
    print(f"✅ 转换成功: {output_path}")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python pdf_to_raw.py <PDF文件路径>")
        print("示例: python pdf_to_raw.py 'C:/Users/18969/Documents/paper.pdf'")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    success = pdf_to_markdown(pdf_file)
    sys.exit(0 if success else 1)