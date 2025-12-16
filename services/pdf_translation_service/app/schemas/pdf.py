from pydantic import BaseModel
from typing import Optional, Dict, Any

class PDFTranslateResponse(BaseModel):
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[Dict[str, str]] = None
