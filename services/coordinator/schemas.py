from typing import List, Optional
from pydantic import BaseModel


class FileItem(BaseModel):
    type: str  # pdf / image
    url: str


class CoordinateRequest(BaseModel):
    query: str
    files: Optional[List[FileItem]] = []


class CoordinateResponse(BaseModel):
    intent: str
    result: dict
