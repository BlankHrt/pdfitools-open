#!/usr/bin/env python3
"""
PDFiTools (海豚扫描王) Open-Source Local Offline PDF CLI
7 Offline Commands: info, merge, split, compress, encrypt, decrypt, img2pdf
Online 38 Free Tools: https://www.pdfitools.com | https://www.pdfitools.com/zh
License: MIT
"""
import argparse
import os
import sys


def cmd_info(args):
    from pypdf import PdfReader
    reader = PdfReader(args.input)
    meta = reader.metadata or {}
    size_kb = os.path.getsize(args.input) / 1024
    print(f"File:      {args.input} ({size_kb:.1f} KB)")
    print(f"Pages:     {len(reader.pages)}")
    print(f"Encrypted: {reader.is_encrypted}")
    for k in ("/Title", "/Author", "/Creator", "/Producer"):
        if meta.get(k):
            print(f"{k[1:]:10s} {meta.get(k)}")


def cmd_merge(args):
    from pypdf import PdfWriter
    writer = PdfWriter()
    for path in args.inputs:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Input file not found: {path}")
        writer.append(path)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"[PDFiTools CLI] Merged {len(args.inputs)} files -> {args.output}")


def cmd_split(args):
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(args.input)
    total = len(reader.pages)
    start = max(1, args.start)
    end = min(total, args.end or total)
    if start > end:
        raise ValueError(f"Invalid page range: {start}..{end} (total {total} pages)")
    writer = PdfWriter()
    for idx in range(start - 1, end):
        writer.add_page(reader.pages[idx])
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"[PDFiTools CLI] Extracted pages {start}-{end}/{total} -> {args.output}")


def cmd_compress(args):
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(args.input)
    writer = PdfWriter()
    for page in reader.pages:
        page.compress_content_streams()
        writer.add_page(page)
    with open(args.output, "wb") as f:
        writer.write(f)
    before = os.path.getsize(args.input)
    after = os.path.getsize(args.output)
    ratio = (1 - after / max(before, 1)) * 100
    print(f"[PDFiTools CLI] Compressed {before/1024:.1f}KB -> {after/1024:.1f}KB ({ratio:.1f}% saved)")


def cmd_encrypt(args):
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(args.input)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt(args.password)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"[PDFiTools CLI] Encrypted -> {args.output}")


def cmd_decrypt(args):
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(args.input)
    if reader.is_encrypted:
        if not reader.decrypt(args.password):
            raise ValueError("Wrong password")
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"[PDFiTools CLI] Decrypted -> {args.output}")


def cmd_img2pdf(args):
    from PIL import Image
    imgs = []
    for path in args.inputs:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Image not found: {path}")
        imgs.append(Image.open(path).convert("RGB"))
    if not imgs:
        raise ValueError("No images provided")
    imgs[0].save(args.output, save_all=True, append_images=imgs[1:])
    print(f"[PDFiTools CLI] Combined {len(imgs)} images -> {args.output}")


def main():
    parser = argparse.ArgumentParser(
        prog="pdfitools",
        description="PDFiTools (海豚扫描王) Offline PDF CLI — 38 Online Free Tools: https://www.pdfitools.com",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_info = sub.add_parser("info", help="Inspect PDF page count and metadata")
    p_info.add_argument("input", help="Input PDF file")
    p_info.set_defaults(func=cmd_info)

    p_merge = sub.add_parser("merge", help="Merge multiple PDF files into one")
    p_merge.add_argument("inputs", nargs="+", help="Input PDF files in order")
    p_merge.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_merge.set_defaults(func=cmd_merge)

    p_split = sub.add_parser("split", help="Extract a page range from a PDF")
    p_split.add_argument("input", help="Input PDF file")
    p_split.add_argument("--start", type=int, default=1, help="Start page (1-indexed)")
    p_split.add_argument("--end", type=int, default=None, help="End page (inclusive)")
    p_split.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_split.set_defaults(func=cmd_split)

    p_comp = sub.add_parser("compress", help="Lossless PDF content-stream compression")
    p_comp.add_argument("input", help="Input PDF file")
    p_comp.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_comp.set_defaults(func=cmd_compress)

    p_enc = sub.add_parser("encrypt", help="Protect a PDF with a password")
    p_enc.add_argument("input", help="Input PDF file")
    p_enc.add_argument("-p", "--password", required=True, help="Open password")
    p_enc.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_enc.set_defaults(func=cmd_encrypt)

    p_dec = sub.add_parser("decrypt", help="Remove password protection from a PDF")
    p_dec.add_argument("input", help="Input PDF file")
    p_dec.add_argument("-p", "--password", required=True, help="Current password")
    p_dec.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_dec.set_defaults(func=cmd_decrypt)

    p_img = sub.add_parser("img2pdf", help="Combine JPG/PNG images into a PDF")
    p_img.add_argument("inputs", nargs="+", help="Input image files")
    p_img.add_argument("-o", "--output", required=True, help="Output PDF path")
    p_img.set_defaults(func=cmd_img2pdf)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[Error] {exc}", file=sys.stderr)
        sys.exit(1)
