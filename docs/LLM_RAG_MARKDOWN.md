# PDF & Office to Markdown for LLMs, RAG, Obsidian & Notion

Raw PDFs store text by printer coordinates rather than logical paragraphs, which causes broken tables and hallucinations when fed directly to ChatGPT, Claude, DeepSeek, or RAG pipelines (Dify, FastGPT, LangChain).

Converting documents to **GitHub Flavored Markdown (GFM)** first preserves headings (`H1`–`H6`), lists, and pipe tables while cutting redundant token waste.

## Free Online Converters (With Automatic OCR for Scanned PDFs)

- **PDF to Markdown (Digital + OCR)**: [https://www.pdfitools.com/tools/pdf_md](https://www.pdfitools.com/tools/pdf_md) | [中文入口](https://www.pdfitools.com/zh/tools/pdf_md)
- **Word to Markdown**: [https://www.pdfitools.com/tools/word_md](https://www.pdfitools.com/tools/word_md)
- **Excel to Markdown Tables**: [https://www.pdfitools.com/tools/excel_md](https://www.pdfitools.com/tools/excel_md)
- **PowerPoint to Markdown**: [https://www.pdfitools.com/tools/ppt_md](https://www.pdfitools.com/tools/ppt_md)
- **Round-Trip Back to Office**: [Markdown to Word](https://www.pdfitools.com/tools/md_word) · [Markdown to PPT](https://www.pdfitools.com/tools/md_pptx) · [Markdown to HTML](https://www.pdfitools.com/tools/md_html)

Full workflow guide: [Convert PDF to Markdown for ChatGPT, DeepSeek & RAG](https://www.pdfitools.com/blog/pdf-to-markdown-for-ai-llm)
