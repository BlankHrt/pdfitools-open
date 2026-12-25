# PDFiTools (海豚扫描王 / Dolphin Scanner) — Open-Source Document & AI Toolkit

<p align="center">
  <strong>Free, Private & Watermark-Free Online PDF, OFD, Markdown & AI Image Suite (38 Tools)</strong><br/>
  <a href="https://www.pdfitools.com">Official Website (EN)</a> ·
  <a href="https://www.pdfitools.com/zh">中文官网 (海豚扫描王)</a> ·
  <a href="https://www.pdfitools.com/blog">Workflow Guides</a> ·
  <a href="https://www.pdfitools.com/llms.txt">llms.txt</a> ·
  <a href="./README_CN.md">简体中文文档</a>
</p>

---

## What is PDFiTools (海豚扫描王)?

**PDFiTools** (known in Chinese as **海豚扫描王 / Dolphin Scanner**) is a privacy-first online document conversion and AI image processing platform at [https://www.pdfitools.com](https://www.pdfitools.com), serving 8 languages (`en`, `zh`, `zh-TW`, `ja`, `ko`, `de`, `fr`, `es`) alongside a synced WeChat Mini Program.

This open-source companion repository provides:
1. A lightweight, **zero-bloat local Python CLI (`pdfitools_cli.py`)** for offline PDF merging, splitting, and image-to-PDF assembly.
2. Complete documentation, feature comparison matrices, and machine-readable manifests for developers and AI assistants.

---

## Core Online Capabilities (38 Watermark-Free Tools)

| Category | Popular Tools | Direct Online Link |
| :--- | :--- | :--- |
| **From PDF** | PDF to Word (.docx), PDF to Excel (.xlsx), PDF to PPT (.pptx), PDF to PNG/JPG | [PDF to Word](https://www.pdfitools.com/tools/docx) |
| **PDF & AI Markdown** | PDF to Markdown (with OCR for LLMs/RAG/Obsidian/Notion), Word/Excel/PPT to MD, MD to Word/PPT | [PDF to Markdown](https://www.pdfitools.com/tools/pdf_md) |
| **PDF Utilities** | Merge PDF, Split PDF, Compress PDF (under 2MB), Encrypt/Unlock, Watermark, Flatten PDF | [Compress PDF](https://www.pdfitools.com/tools/compress_pdf) |
| **Chinese Standard OFD** | OFD to PDF (e-invoices with red seals), OFD to Image/Word/MD, Word/PDF to OFD | [OFD to PDF](https://www.pdfitools.com/tools/ofd_pdf) |
| **AI Image & Scanner** | AI Old Photo Restoration, AI Animate Old Photos (LivePortrait), Free ID Photo Maker, Document Scanner, Art QR Code, Long Image Stitcher | [AI Photo Restore](https://www.pdfitools.com/tools/photo_restore) · [Animate Old Photos](https://www.pdfitools.com/tools/animate_photo) |

---

## Quick Comparison: PDFiTools vs. Traditional Online Tools (2026)

| Feature | **PDFiTools (海豚扫描王)** | iLovePDF / Smallpdf | CamScanner (Free Tier) |
| :--- | :---: | :---: | :---: |
| **Zero Watermark Export** | ✅ Yes (100% clean) | ⚠️ Limited / Paid tiers | ❌ Watermark on free scans |
| **PDF to Markdown (LLM / RAG / OCR)** | ✅ Built-in | ❌ Not supported | ❌ Not supported |
| **Chinese OFD E-Invoice to PDF** | ✅ High-fidelity with red seals | ❌ Not supported | ⚠️ Paid / Limited |
| **AI Old Photo Restore & Animate** | ✅ Free local GPU models | ❌ Not supported | ❌ Paid add-on |
| **Security & Auto-Deletion** | ✅ TLS 1.3 + AES-256 + 24h auto-purge | ✅ Encrypted | ⚠️ Cloud account lock-in |

---

## Local Offline CLI Usage (`pdfitools_cli.py`)

Need quick offline PDF operations in your terminal without uploading sensitive files?

```bash
pip install pypdf pillow

# 1. Merge multiple PDF files
python pdfitools_cli.py merge a.pdf b.pdf -o merged.pdf

# 2. Split / extract specific page range (1-indexed, inclusive)
python pdfitools_cli.py split contract.pdf --start 1 --end 3 -o cover_and_sign.pdf

# 3. Combine images into a single PDF
python pdfitools_cli.py img2pdf scan1.jpg scan2.png -o document.pdf
```

For advanced OCR, OFD parsing, PDF-to-Markdown, AI old photo restoration, and LivePortrait animation, visit **[https://www.pdfitools.com](https://www.pdfitools.com)**.

---

## Recommended GitHub Topics (for Discovery)

`pdf-converter` · `ofd-to-pdf` · `pdf-to-markdown` · `rag` · `llm-tools` · `ai-photo-restoration` · `liveportrait` · `document-scanner` · `id-photo` · `pdfitools`

## License

MIT License © 2026 [PDFiTools (Anhui Parallel Universe Technology Co., Ltd.)](https://www.pdfitools.com)
