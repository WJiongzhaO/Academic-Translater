
import fitz  # PyMuPDF
from typing import List, Tuple
from .blocks import (
    Span, Line, TextBlock, ImageBlock, Page, gen_id
)

import io


# =====================================================
# Helper: check if block is meaningful text
# =====================================================

def is_meaningful_text(text: str) -> bool:
    """
    判断提取出的文本是否有意义。
    过滤掉大量的空白行、无效字符。
    """
    if not text:
        return False
    stripped = text.strip()
    if stripped == "":
        return False
    # 排除只有符号的行，如 "—", "-"
    if len(stripped) <= 1 and not stripped.isalnum():
        return False
    return True


# =====================================================
# PDFParser 主类
# =====================================================

class PDFParser:
    """
    负责 PDF 的基础解析：
    - 提取 span / line / blocks
    - 提取图片 bytes
    - 返回 Page 结构（不处理公式）
    """

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = fitz.open(pdf_path)

    # -----------------------------------------------------
    # 解析 span 列表 → Line
    # -----------------------------------------------------

    def _parse_spans(self, spans) -> List[Span]:
        parsed_spans = []
        for s in spans:
            parsed_spans.append(
                Span(
                    text=s.get("text", ""),
                    font=s.get("font", ""),
                    size=s.get("size", 0.0),
                    color=s.get("color", (0, 0, 0)),
                    bbox=s.get("bbox", (0, 0, 0, 0)),
                )
            )
        return parsed_spans

    # -----------------------------------------------------
    # 解析页面文本 block → TextBlock
    # -----------------------------------------------------

    def _parse_text_blocks(self, page) -> List[TextBlock]:
        """
        PyMuPDF 的 page.get_text("dict") 结构：
        {
            "blocks": [
                {
                    "type": 0,     # 文本
                    "bbox": ...
                    "lines": [
                        {"spans": [...], "bbox": ...}
                    ]
                }
            ]
        }
        """
        text_blocks = []
        raw = page.get_text("dict")

        for b in raw["blocks"]:
            if b["type"] != 0:
                continue  # 忽略图片 block（我们自己处理）

            lines = []
            for line in b.get("lines", []):
                spans = self._parse_spans(line.get("spans", []))
                if not spans:
                    continue
                text_str = "".join(s.text for s in spans)
                if not is_meaningful_text(text_str):
                    continue

                lines.append(Line(spans=spans, bbox=line.get("bbox", (0, 0, 0, 0))))

            if not lines:
                continue

            text_blocks.append(
                TextBlock(
                    id=gen_id("TXT"),
                    lines=lines,
                    bbox=b.get("bbox", (0, 0, 0, 0)),
                    page_num=page.number,
                )
            )

        return text_blocks

    # -----------------------------------------------------
    # 提取图片 → ImageBlock
    # -----------------------------------------------------

    def _parse_images(self, page) -> List[ImageBlock]:
        """
        提取 PyMuPDF 嵌入图片。
        这里不进行 OCR，也不进行过滤，交由上层 layout 决定。
        """
        images = []
        img_list = page.get_images(full=True)

        for img_index, img in enumerate(img_list):
            xref = img[0]
            try:
                pix = fitz.Pixmap(self.doc, xref)
                if pix.n < 5:
                    img_bytes = pix.tobytes("png")
                else:
                    pix = fitz.Pixmap(fitz.csRGB, pix)
                    img_bytes = pix.tobytes("png")

                bbox = page.get_image_bbox(img)

                images.append(
                    ImageBlock(
                        id=gen_id("IMG"),
                        img_bytes=img_bytes,
                        bbox=bbox,
                        page_num=page.number,
                    )
                )
            except Exception:
                continue

        return images

    # -----------------------------------------------------
    # 解析整个页面 → Page 结构
    # -----------------------------------------------------

    def parse_page(self, page_num: int) -> Page:
        page = self.doc[page_num]

        # 解析文本
        text_blocks = self._parse_text_blocks(page)

        # 提取图片
        image_blocks = self._parse_images(page)

        # 初步块列表（布局排序在 layout.py）
        blocks = text_blocks + image_blocks

        return Page(
            number=page.number,
            width=page.rect.width,
            height=page.rect.height,
            blocks=blocks,
        )

    # -----------------------------------------------------
    # 整个文档
    # -----------------------------------------------------

    def parse_document(self) -> List[Page]:
        pages = []
        for i in range(len(self.doc)):
            pages.append(self.parse_page(i))
        return pages
