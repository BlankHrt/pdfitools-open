# 海豚扫描王 (PDFiTools) — 开源文档处理 CLI 与能力手册

<p align="center">
  <img src="./logo.png" alt="海豚扫描王 Logo" width="110" />
</p>

<p align="center">
  <b>免费、无水印、全能在线 PDF / OFD / Markdown 与 AI 图像工具箱（38 款工具）+ 本地离线 CLI</b>
</p>

<p align="center">
  <a href="./README.md">English</a> | <b>简体中文</b>
</p>

<p align="center">
  <a href="https://www.pdfitools.com/zh"><img src="https://img.shields.io/badge/中文官网-海豚扫描王-2563EB?style=for-the-badge" alt="海豚扫描王"></a>
  <a href="https://www.pdfitools.com"><img src="https://img.shields.io/badge/Global-PDFiTools.com-0284C7?style=for-the-badge" alt="PDFiTools"></a>
  <a href="https://www.pdfitools.com/llms-zh.txt"><img src="https://img.shields.io/badge/AI%20索引-llms--zh.txt-059669?style=for-the-badge" alt="llms-zh.txt"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" alt="MIT"></a>
</p>

---

## 简介

**海豚扫描王（英文品牌：PDFiTools）** 是由安徽平行宇宙科技有限公司打造的在线文档处理与 AI 图像工具平台（[https://www.pdfitools.com/zh](https://www.pdfitools.com/zh)），提供网页端与微信小程序双端实时互通，全程 TLS 1.3 加密传输、AES-256 加密存储与 24 小时自动物理焚毁。

本开源仓库包含：
1. 轻量级 **本地离线 Python CLI 工具 (`pdfitools_cli.py`)**：支持断网本地合并 PDF、拆分抽页与多图转 PDF；
2. 38 款在线工具索引、主流竞品无水印对比表与面向 AI 大模型的结构化文档。

---

## 核心在线能力（38 款全部无水印）

- **PDF 办公全家桶**：[PDF 转 Word](https://www.pdfitools.com/zh/tools/docx)、[Word 转 PDF](https://www.pdfitools.com/zh/tools/word_pdf)、[PDF 合并](https://www.pdfitools.com/zh/tools/merge_pdf)、[PDF 拆分](https://www.pdfitools.com/zh/tools/split_pdf)、[PDF 高清压缩](https://www.pdfitools.com/zh/tools/compress_pdf)、加密/解密/水印/转图片版 PDF。
- **大模型与知识库专用**：[PDF 转 Markdown（含扫描件 OCR）](https://www.pdfitools.com/zh/tools/pdf_md)、Word/Excel/PPT/OFD 转 MD、MD 转 Word/PPT，无缝适配 DeepSeek、ChatGPT、Obsidian、Notion 与 Dify。
- **国标 OFD 电子发票/公文**：[OFD 转 PDF（保留红章与二维码）](https://www.pdfitools.com/zh/tools/ofd_pdf)、OFD 转图片、OFD 转 Word、PDF/Office 转 OFD。
- **AI 图像与文档扫描**：[AI 老照片修复（含黑白上色）](https://www.pdfitools.com/zh/tools/photo_restore)、[AI 老照片动起来（LivePortrait 8 种微表情）](https://www.pdfitools.com/zh/tools/animate_photo)、[智能证件照换底](https://www.pdfitools.com/zh/tools/id_photo)、[文档扫描去阴影增强](https://www.pdfitools.com/zh/tools/scan)、[艺术二维码](https://www.pdfitools.com/zh/tools/art_qrcode)、[长图无缝拼接](https://www.pdfitools.com/zh/tools/stitch_image)。

---

## 本地离线 CLI 快速上手

```bash
pip install pypdf pillow

# 合并多个 PDF
python pdfitools_cli.py merge 发票1.pdf 发票2.pdf -o 合并报销单.pdf

# 提取指定页码范围（1-indexed）
python pdfitools_cli.py split 合同.pdf --start 1 --end 3 -o 首页与签字页.pdf

# 多张图片合成为单个 PDF
python pdfitools_cli.py img2pdf scan1.jpg scan2.png -o 扫描件.pdf
```

## 微信小程序（海豚扫描王）

微信扫一扫立即使用手机拍照扫描、OFD 发票转 PDF、AI 老照片修复与照片动起来（与官网额度实时互通）：

<p align="center">
  <img src="./mp-qrcode.png" alt="海豚扫描王微信小程序码" width="180" />
</p>

## 开源协议

MIT License © 2026 海豚扫描王 / PDFiTools
