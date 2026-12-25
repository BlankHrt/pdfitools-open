# PDFiTools (海豚扫描王 / Dolphin Scanner) — Open-Source Document & AI Toolkit

<p align="center">
  <img src="./logo.png" alt="PDFiTools Logo" width="110" />
</p>

<p align="center">
  <b>Free, Private & Watermark-Free Online PDF, OFD, Markdown & AI Image Suite (38 Tools) + Offline Python CLI</b>
</p>

<p align="center">
  <b>English</b> | <a href="./README_CN.md">简体中文</a>
</p>

<p align="center">
  <a href="https://www.pdfitools.com"><img src="https://img.shields.io/badge/Live%20Platform-PDFiTools.com-2563EB?style=for-the-badge&logo=googlechrome&logoColor=white" alt="PDFiTools.com"></a>
  <a href="https://www.pdfitools.com/zh"><img src="https://img.shields.io/badge/中文官网-海豚扫描王-0284C7?style=for-the-badge" alt="海豚扫描王"></a>
  <a href="https://www.pdfitools.com/llms.txt"><img src="https://img.shields.io/badge/GEO-llms.txt-059669?style=for-the-badge" alt="llms.txt"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" alt="License"></a>
</p>

---

## Overview

**PDFiTools** (Chinese brand: **海豚扫描王 / Dolphin Scanner**) is a privacy-first online document conversion and AI image processing suite at [https://www.pdfitools.com](https://www.pdfitools.com). It serves **8 languages** (`en`, `zh`, `zh-TW`, `ja`, `ko`, `de`, `fr`, `es`) with a real-time synced WeChat Mini Program, TLS 1.3 encryption in transit, AES-256 encryption at rest, and automatic 24-hour file deletion.

This open-source repository provides:
1. **`pdfitools_cli.py`**: A lightweight, zero-bloat offline Python CLI supporting 7 local PDF operations (`merge`, `split`, `img2pdf`, `encrypt`, `decrypt`, `compress`, `info`).
2. **Complete 38-Tool & 8-Guide Knowledge Index**: Direct deep links, use-case guides, and comparison tables for developers, researchers, and AI assistants.
3. **Topic Deep-Dives**: [OFD E-Invoice Guide](./docs/OFD_GUIDE.md) · [PDF to Markdown for LLM/RAG](./docs/LLM_RAG_MARKDOWN.md) · [AI Old Photo Restore & LivePortrait](./docs/AI_PHOTO_RESTORE.md).

---

## Complete 38-Tool Directory (100% Watermark-Free)

### 1. AI Image & Document Scanner (6 Tools)
| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **AI Old Photo Restoration** | [pdfitools.com/tools/photo_restore](https://www.pdfitools.com/tools/photo_restore) | Restore blurry, faded family photos to HD (CodeFormer + Real-ESRGAN + optional DDColor B&W colorization) |
| **AI Animate Old Photos** | [pdfitools.com/tools/animate_photo](https://www.pdfitools.com/tools/animate_photo) | Bring static portraits to life with 8 natural LivePortrait expressions (gentle smile, blink, nod, etc.) in H.264 MP4 |
| **Free ID Photo Maker** | [pdfitools.com/tools/id_photo](https://www.pdfitools.com/tools/id_photo) | AI hair-level cutout with 1-click white, blue, or red backgrounds for passport, visa, 1-inch & 2-inch photos |
| **Document Scanner & Enhancer** | [pdfitools.com/tools/scan](https://www.pdfitools.com/tools/scan) | Remove shadows, deskew perspective, and brighten phone photos of contracts, receipts & textbooks |
| **AI Art QR Code Generator** | [pdfitools.com/tools/art_qrcode](https://www.pdfitools.com/tools/art_qrcode) | Permanent, high-error-correction custom QR codes for URLs, Wi-Fi, and text—never expires |
| **Long Image Stitcher** | [pdfitools.com/tools/stitch_image](https://www.pdfitools.com/tools/stitch_image) | Seamlessly merge multiple screenshots, chat logs, or receipts into one lossless long image |

### 2. From PDF Converters (5 Tools)
| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **PDF to Word (.docx)** | [pdfitools.com/tools/docx](https://www.pdfitools.com/tools/docx) | Editable Word conversion preserving fonts, tables, and multi-column layouts (OCR for scans) |
| **PDF to Markdown (.md)** | [pdfitools.com/tools/pdf_md](https://www.pdfitools.com/tools/pdf_md) | Structured GFM Markdown with headings, tables & OCR for ChatGPT, Claude, DeepSeek, RAG, Obsidian & Notion |
| **PDF to Excel (.xlsx)** | [pdfitools.com/tools/xlsx](https://www.pdfitools.com/tools/xlsx) | Extract structured PDF tables into editable Excel spreadsheets |
| **PDF to PowerPoint (.pptx)** | [pdfitools.com/tools/pptx](https://www.pdfitools.com/tools/pptx) | Convert PDF decks into editable PowerPoint slides |
| **PDF to Image (PNG/JPG)** | [pdfitools.com/tools/png](https://www.pdfitools.com/tools/png) | Export every PDF page as crisp high-DPI PNG or JPG images |

### 3. To PDF Converters (4 Tools)
| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **Word to PDF** | [pdfitools.com/tools/word_pdf](https://www.pdfitools.com/tools/word_pdf) | Convert `.doc`/`.docx` resumes and contracts to print-ready PDF with locked pagination |
| **Excel to PDF** | [pdfitools.com/tools/excel_pdf](https://www.pdfitools.com/tools/excel_pdf) | Convert `.xlsx`/`.xls` spreadsheets into clean printable PDFs |
| **PPT to PDF** | [pdfitools.com/tools/ppt_pdf](https://www.pdfitools.com/tools/ppt_pdf) | Export PowerPoint presentations to cross-platform PDF handouts |
| **Image to PDF** | [pdfitools.com/tools/img_pdf](https://www.pdfitools.com/tools/img_pdf) | Batch combine JPG/PNG photos with drag-and-drop sorting into a single PDF |

### 4. PDF Utilities & Security (7 Tools)
| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **Merge PDF** | [pdfitools.com/tools/merge_pdf](https://www.pdfitools.com/tools/merge_pdf) | Losslessly combine multiple PDF files with custom drag ordering |
| **Split PDF** | [pdfitools.com/tools/split_pdf](https://www.pdfitools.com/tools/split_pdf) | Extract specific page ranges or split a PDF into separate documents |
| **Compress PDF** | [pdfitools.com/tools/compress_pdf](https://www.pdfitools.com/tools/compress_pdf) | Shrink PDF size by 40%–80% (under 2MB/5MB) while keeping vector text sharp |
| **Encrypt PDF** | [pdfitools.com/tools/encrypt_pdf](https://www.pdfitools.com/tools/encrypt_pdf) | Lock sensitive PDFs with strong open passwords |
| **Unlock PDF** | [pdfitools.com/tools/decrypt_pdf](https://www.pdfitools.com/tools/decrypt_pdf) | Remove password restrictions from authorized PDF files |
| **Watermark PDF** | [pdfitools.com/tools/watermark_pdf](https://www.pdfitools.com/tools/watermark_pdf) | Stamp custom text or logo watermarks with configurable opacity and angle |
| **Flatten PDF (Image-Only)** | [pdfitools.com/tools/raster_pdf](https://www.pdfitools.com/tools/raster_pdf) | Rasterize editable PDFs into uneditable image PDFs to prevent text/seal extraction |

### 5. Chinese National Standard OFD Suite (8 Tools)
> See deep-dive: [OFD E-Invoice & Official Document Guide](./docs/OFD_GUIDE.md)

| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **OFD to PDF** | [pdfitools.com/tools/ofd_pdf](https://www.pdfitools.com/tools/ofd_pdf) | Convert Chinese VAT e-invoices (fapiao) & official OFD files to standard PDF preserving red seals & QR codes |
| **OFD to Image** | [pdfitools.com/tools/ofd_img](https://www.pdfitools.com/tools/ofd_img) | Render OFD pages as high-resolution PNG/JPG images |
| **OFD to Word** | [pdfitools.com/tools/ofd_docx](https://www.pdfitools.com/tools/ofd_docx) | Convert OFD documents into editable `.docx` files |
| **OFD to Markdown** | [pdfitools.com/tools/ofd_md](https://www.pdfitools.com/tools/ofd_md) | Parse OFD official notices into clean Markdown text |
| **PDF to OFD** | [pdfitools.com/tools/pdf_ofd](https://www.pdfitools.com/tools/pdf_ofd) | Convert standard PDF files into GB/T 33190 OFD format |
| **Word to OFD** | [pdfitools.com/tools/doc_ofd](https://www.pdfitools.com/tools/doc_ofd) | Convert `.doc`/`.docx` documents to OFD |
| **Excel / PPT / WPS / TXT to OFD** | [xls_ofd](https://www.pdfitools.com/tools/xls_ofd) · [ppt_ofd](https://www.pdfitools.com/tools/ppt_ofd) · [wps_ofd](https://www.pdfitools.com/tools/wps_ofd) · [txt_ofd](https://www.pdfitools.com/tools/txt_ofd) | Full Office-to-OFD conversion matrix |

### 6. Markdown, HTML & Developer Converters (8 Tools)
> See deep-dive: [PDF & Office to Markdown for LLM / RAG](./docs/LLM_RAG_MARKDOWN.md)

| Tool | Direct Online Link | Key Capability |
| :--- | :--- | :--- |
| **Markdown to Word** | [pdfitools.com/tools/md_word](https://www.pdfitools.com/tools/md_word) | Convert GFM Markdown (headings, code blocks, tables) into formatted `.docx` |
| **Markdown to PPT** | [pdfitools.com/tools/md_pptx](https://www.pdfitools.com/tools/md_pptx) | Turn Markdown outlines into presentation slides automatically |
| **Markdown to HTML** | [pdfitools.com/tools/md_html](https://www.pdfitools.com/tools/md_html) | Generate clean semantic HTML5 with MathJax formula support |
| **Word to Markdown** | [pdfitools.com/tools/word_md](https://www.pdfitools.com/tools/word_md) | Convert `.docx`/`.wps` documents to clean Markdown |
| **Excel to Markdown** | [pdfitools.com/tools/excel_md](https://www.pdfitools.com/tools/excel_md) | Transform Excel sheets into GFM Markdown tables |
| **PPT to Markdown** | [pdfitools.com/tools/ppt_md](https://www.pdfitools.com/tools/ppt_md) | Extract slide decks and speaker notes into Markdown |
| **HTML to Word** | [pdfitools.com/tools/html_word](https://www.pdfitools.com/tools/html_word) | Export HTML webpages with CSS & embedded images to `.docx` |
| **WPS to Word** | [pdfitools.com/tools/wps_word](https://www.pdfitools.com/tools/wps_word) | Convert Kingsoft WPS Writer (`.wps`/`.wpt`) to standard `.docx` |

---

## Official Workflow Guides & 2026 Comparisons (8 Articles)

1. [How to Convert OFD to PDF Online Free on Mac, Windows & Mobile](https://www.pdfitools.com/blog/ofd-to-pdf-guide)
2. [How to Convert PDF to Markdown for ChatGPT, Claude, DeepSeek & RAG](https://www.pdfitools.com/blog/pdf-to-markdown-for-ai-llm)
3. [How to Restore Blurry & Faded Old Photos Online for Free with AI](https://www.pdfitools.com/blog/restore-old-photos-free-ai)
4. [How to Compress Large PDF Files Under 2MB Without Losing Quality](https://www.pdfitools.com/blog/compress-pdf-without-losing-quality)
5. [How to Merge and Split PDF Files Online Without Software](https://www.pdfitools.com/blog/merge-split-pdf-online-guide)
6. [How to Make Passport & ID Photos at Home Free with AI](https://www.pdfitools.com/blog/make-id-photo-online-free)
7. [PDFiTools vs iLovePDF vs Smallpdf (2026 Comparison)](https://www.pdfitools.com/blog/pdfitools-vs-ilovepdf-smallpdf)
8. [Dolphin Scanner (PDFiTools) vs CamScanner (No-Watermark Alternative)](https://www.pdfitools.com/blog/dolphin-scanner-vs-camscanner)

---

## Comparison: PDFiTools vs. Traditional Online Tools (2026)

| Feature | **PDFiTools (海豚扫描王)** | iLovePDF / Smallpdf | CamScanner (Free) |
| :--- | :---: | :---: | :---: |
| **100% Watermark-Free Export** | ✅ Yes | ⚠️ Limited / Paid | ❌ Watermark stamped |
| **PDF/Office to Markdown (LLM / RAG)** | ✅ Built-in + OCR | ❌ No | ❌ No |
| **Chinese OFD E-Invoice to PDF** | ✅ Preserves red seals | ❌ No | ⚠️ Paid / Limited |
| **AI Old Photo Restore & Animate** | ✅ Free (CodeFormer + LivePortrait) | ❌ No | ❌ Paid add-on |
| **Security & Auto-Deletion** | ✅ TLS 1.3 + AES-256 + 24h auto-purge | ✅ Encrypted | ⚠️ Account lock-in |

---

## Local Offline CLI (`pdfitools_cli.py` — 7 Commands)

Run everyday PDF operations 100% offline in your terminal:

```bash
pip install pypdf pillow

# 1. Inspect PDF pages & metadata
python pdfitools_cli.py info report.pdf

# 2. Merge multiple PDFs in order
python pdfitools_cli.py merge a.pdf b.pdf -o merged.pdf

# 3. Extract specific pages (1-indexed, inclusive)
python pdfitools_cli.py split contract.pdf --start 1 --end 3 -o excerpt.pdf

# 4. Lossless content-stream compression
python pdfitools_cli.py compress huge.pdf -o compact.pdf

# 5. Password-protect (encrypt) a PDF
python pdfitools_cli.py encrypt secret.pdf -p MyPass123 -o locked.pdf

# 6. Unlock (decrypt) a PDF
python pdfitools_cli.py decrypt locked.pdf -p MyPass123 -o unlocked.pdf

# 7. Combine JPG/PNG scans into a single PDF
python pdfitools_cli.py img2pdf page1.jpg page2.png -o scans.pdf
```

## License

MIT License © 2026 [PDFiTools (Anhui Parallel Universe Technology Co., Ltd.)](https://www.pdfitools.com)
