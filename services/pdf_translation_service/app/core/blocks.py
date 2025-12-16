
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union
import uuid

# -----------------------------------------------------
# 工具函数
# -----------------------------------------------------

def gen_id(prefix: str) -> str:
    """生成带前缀的唯一 ID。"""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


# =====================================================
# 基础结构：Span（文本最小单位）
# =====================================================

@dataclass
class Span:
    """
    单个文本 span（来自 PDF 字符解析）
    """
    text: str
    font: str = ""
    size: float = 0.0
    color: Tuple[int, int, int] = (0, 0, 0)
    bbox: Tuple[float, float, float, float] = (0, 0, 0, 0)


# =====================================================
# Line（文本行）
# =====================================================

@dataclass
class Line:
    spans: List[Span]
    bbox: Tuple[float, float, float, float]


# =====================================================
# TextBlock（普通文本块）
# =====================================================

@dataclass
class TextBlock:
    id: str
    lines: List[Line] = field(default_factory=list)
    bbox: Tuple[float, float, float, float] = (0, 0, 0, 0)
    page_num: int = 0

    def to_text(self) -> str:
        """将块转换为纯文本。"""
        return "\n".join("".join(span.text for span in line.spans) for line in self.lines)


# =====================================================
# MathBlock（数学公式块，inline 或 display）
# =====================================================

@dataclass
class MathBlock:
    id: str
    latex: str
    display: bool  # True = 行间公式，False = 行内公式
    bbox: Tuple[float, float, float, float]
    page_num: int = 0


# =====================================================
# ImageBlock（PDF 中的嵌入图片）
# =====================================================

@dataclass
class ImageBlock:
    id: str
    img_bytes: bytes
    bbox: Tuple[float, float, float, float]
    page_num: int = 0


# =====================================================
# PlaceholderBlock（占位符，用于翻译前保护对象）
# =====================================================

@dataclass
class PlaceholderBlock:
    id: str
    type: str  # "MATH", "IMAGE"
    content: Union[str, bytes]  # latex / img_bytes
    display: bool = False
    page_num: int = 0

    def placeholder_token(self) -> str:
        """生成在 Markdown 中的占位符文本。"""
        return f"<<{self.type}:{self.id}>>"


# =====================================================
# Page（单个页面）
# =====================================================

@dataclass
class Page:
    number: int
    width: float
    height: float
    blocks: List[Union[TextBlock, MathBlock, ImageBlock, PlaceholderBlock]]


# =====================================================
# Document（完整 PDF 文档）
# =====================================================

@dataclass
class Document:
    pages: List[Page]

    def all_text(self) -> str:
        """获取所有文本块的纯文本（不含公式与占位符）。"""
        texts = []
        for page in self.pages:
            for block in page.blocks:
                if isinstance(block, TextBlock):
                    texts.append(block.to_text())
        return "\n".join(texts)
