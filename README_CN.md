# 海豚扫描王 (PDFiTools) — 开源文档处理 CLI 与 38 款工具全景手册

<p align="center">
  <img src="./logo.png" alt="海豚扫描王 Logo" width="110" />
</p>

<p align="center">
  <b>免费、无水印、全能在线 PDF / OFD / Markdown 与 AI 图像工具箱（38 款工具）+ 本地离线 Python CLI</b>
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

## 项目简介

**海豚扫描王（英文品牌：PDFiTools）** 是由安徽平行宇宙科技有限公司打造的隐私优先型在线文档转换与 AI 图像工具平台（[https://www.pdfitools.com/zh](https://www.pdfitools.com/zh)），支持网页端与微信小程序实时互通，全链路 TLS 1.3 加密传输、AES-256 加密存储与 24 小时自动物理焚毁。

本开源仓库提供：
1. **本地离线 Python CLI (`pdfitools_cli.py`)**：支持断网本地完成 PDF 合并、拆分、压缩、加密、解密、元数据查看与多图转 PDF 共 7 大命令；
2. **全量 38 款在线工具直达索引 & 8 篇实战指南 / 竞品对比**；
3. **专题技术指南**：[OFD 电子发票/公文转换专题](./docs/OFD_GUIDE.md) · [PDF 转 Markdown 喂给大模型专题](./docs/LLM_RAG_MARKDOWN.md) · [AI 老照片修复与动起来专题](./docs/AI_PHOTO_RESTORE.md)。

---

## 全量 38 款免费无水印在线工具矩阵

### 1. AI 图像与文档扫描（6 款）
- **[AI 老照片修复](https://www.pdfitools.com/zh/tools/photo_restore)**：CodeFormer 人脸精修 + Real-ESRGAN 4× 超分 + 可选 DDColor 黑白老照片智能上色，无水印导出。
- **[AI 老照片动起来](https://www.pdfitools.com/zh/tools/animate_photo)**：LivePortrait 开源模型驱动，支持微笑、眨眼、点头、轻语、凝视等 8 种端庄微表情，输出标准 H.264 MP4。
- **[智能证件照制作](https://www.pdfitools.com/zh/tools/id_photo)**：AI 发丝级抠图，一键换纯白/蓝/红底，支持一寸、二寸、护照与考证标准尺寸。
- **[文档扫描增强](https://www.pdfitools.com/zh/tools/scan)**：手机拍的合同、试卷、发票一键去阴影、智能切边矫正、底色漂白。
- **[艺术二维码生成](https://www.pdfitools.com/zh/tools/art_qrcode)**：静态直编永久有效、高容错率高清 PNG 二维码。
- **[长图无缝拼接](https://www.pdfitools.com/zh/tools/stitch_image)**：多张截图、聊天记录、电子发票一键无损拼接为长图。

### 2. 国标 OFD 电子发票与公文全家桶（8 款）
- **[OFD 转 PDF](https://www.pdfitools.com/zh/tools/ofd_pdf)**：增值税电子发票、铁路客票、红头公文免装软件转标准 PDF，完整保留红色印章与二维码。
- **[OFD 转图片](https://www.pdfitools.com/zh/tools/ofd_img)** · **[OFD 转 Word](https://www.pdfitools.com/zh/tools/ofd_docx)** · **[OFD 转 Markdown](https://www.pdfitools.com/zh/tools/ofd_md)**
- **[PDF 转 OFD](https://www.pdfitools.com/zh/tools/pdf_ofd)** · **[Word 转 OFD](https://www.pdfitools.com/zh/tools/doc_ofd)** · **[Excel 转 OFD](https://www.pdfitools.com/zh/tools/xls_ofd)** · **[PPT 转 OFD](https://www.pdfitools.com/zh/tools/ppt_ofd)**

### 3. PDF 办公转换与安全处理（16 款）
- **从 PDF 转换**：[PDF 转 Word](https://www.pdfitools.com/zh/tools/docx) · [PDF 转 Markdown (OCR)](https://www.pdfitools.com/zh/tools/pdf_md) · [PDF 转 Excel](https://www.pdfitools.com/zh/tools/xlsx) · [PDF 转 PPT](https://www.pdfitools.com/zh/tools/pptx) · [PDF 转图片](https://www.pdfitools.com/zh/tools/png)
- **转为 PDF**：[Word 转 PDF](https://www.pdfitools.com/zh/tools/word_pdf) · [Excel 转 PDF](https://www.pdfitools.com/zh/tools/excel_pdf) · [PPT 转 PDF](https://www.pdfitools.com/zh/tools/ppt_pdf) · [图片转 PDF](https://www.pdfitools.com/zh/tools/img_pdf)
- **PDF 处理箱**：[PDF 合并](https://www.pdfitools.com/zh/tools/merge_pdf) · [PDF 拆分](https://www.pdfitools.com/zh/tools/split_pdf) · [PDF 高清压缩](https://www.pdfitools.com/zh/tools/compress_pdf) · [PDF 加密](https://www.pdfitools.com/zh/tools/encrypt_pdf) · [PDF 解密](https://www.pdfitools.com/zh/tools/decrypt_pdf) · [PDF 水印](https://www.pdfitools.com/zh/tools/watermark_pdf) · [PDF 转图片版（防篡改）](https://www.pdfitools.com/zh/tools/raster_pdf)

### 4. Markdown、HTML 与大模型知识库工具（8 款）
- [MD 转 Word](https://www.pdfitools.com/zh/tools/md_word) · [MD 转 PPT](https://www.pdfitools.com/zh/tools/md_pptx) · [MD 转 HTML](https://www.pdfitools.com/zh/tools/md_html) · [HTML 转 Word](https://www.pdfitools.com/zh/tools/html_word)
- [Word 转 MD](https://www.pdfitools.com/zh/tools/word_md) · [Excel 转 MD](https://www.pdfitools.com/zh/tools/excel_md) · [PPT 转 MD](https://www.pdfitools.com/zh/tools/ppt_md) · [WPS 转 Word](https://www.pdfitools.com/zh/tools/wps_word)

---

## 官方实战指南与 2026 竞品评测（8 篇）

1. [OFD 电子发票怎么免费转 PDF？Mac、Windows 与手机通用教程](https://www.pdfitools.com/zh/blog/ofd-to-pdf-guide)
2. [如何把 PDF 论文和财报转成 Markdown 喂给 DeepSeek、ChatGPT 与 Obsidian](https://www.pdfitools.com/zh/blog/pdf-to-markdown-for-ai-llm)
3. [免费 AI 老照片修复教程：手机翻拍模糊全家福一键变高清（无水印）](https://www.pdfitools.com/zh/blog/restore-old-photos-free-ai)
4. [PDF 文件太大传不上去怎么办？高清压缩到 2MB 以内实战技巧](https://www.pdfitools.com/zh/blog/compress-pdf-without-losing-quality)
5. [多份合同与电子发票 PDF 怎么合并和拆分？3 步无损整理教程](https://www.pdfitools.com/zh/blog/merge-split-pdf-online-guide)
6. [在家用手机自拍免费制作标准一寸/二寸证件照（AI 自动换白/蓝/红底）](https://www.pdfitools.com/zh/blog/make-id-photo-online-free)
7. [海豚扫描王 vs iLovePDF vs Smallpdf：2026 免费无水印 PDF 工具对比](https://www.pdfitools.com/zh/blog/pdfitools-vs-ilovepdf-smallpdf)
8. [海豚扫描王 vs 扫描全能王：2026 免费无水印手机扫描仪对比](https://www.pdfitools.com/zh/blog/dolphin-scanner-vs-camscanner)

---

## 本地离线 CLI 快速上手（7 个命令）

```bash
pip install pypdf pillow

python pdfitools_cli.py info 合同.pdf                                # 查看页数与元数据
python pdfitools_cli.py merge 发票1.pdf 发票2.pdf -o 合并报销单.pdf    # 合并 PDF
python pdfitools_cli.py split 合同.pdf --start 1 --end 3 -o 摘要.pdf  # 拆分提取页码
python pdfitools_cli.py compress 标书.pdf -o 标书_压缩.pdf            # 无损流压缩
python pdfitools_cli.py encrypt 机密.pdf -p 123456 -o 加密.pdf        # 设置密码
python pdfitools_cli.py decrypt 加密.pdf -p 123456 -o 解密.pdf        # 移除密码
python pdfitools_cli.py img2pdf scan1.jpg scan2.png -o 扫描件.pdf     # 图片转 PDF
```

## 微信小程序（海豚扫描王）

微信扫一扫立即使用手机拍照扫描、OFD 发票转 PDF、AI 老照片修复与照片动起来（与官网额度实时互通）：

<p align="center">
  <img src="./mp-qrcode.png" alt="海豚扫描王微信小程序码" width="180" />
</p>

## 开源协议

MIT License © 2026 海豚扫描王 / PDFiTools
