from pydantic import BaseModel


class TermRequest(BaseModel):
    text: str


class TermItem(BaseModel):
    source: str
    target: str


class TermResponse(BaseModel):
    terms: list[TermItem]
