import dashscope
import json

from prompt import INTENT_PROMPT
from schemas import CoordinateRequest
from clients import (
    translate_text,
    translate_image,
    translate_pdf,
    query_terms,
)
from config import settings


dashscope.api_key = settings.DASHSCOPE_API_KEY


def detect_intent(query: str) -> dict:
    prompt = INTENT_PROMPT.format(query=query)

    resp = dashscope.Generation.call(
        model="qwen-plus",
        prompt=prompt,
        temperature=0,
        result_format="message",
    )

    content = resp["output"]["choices"][0]["message"]["content"]
    return json.loads(content)


def handle_request(req: CoordinateRequest):
    intent_info = detect_intent(req.query)
    intent = intent_info["intent"]

    result = {}

    if intent == "text_translate":
        result = translate_text(req.query)

    elif intent == "image_translate":
        image_url = req.files[0].url
        result = translate_image(image_url)

    elif intent == "term_query":
        result = query_terms(req.query)

    elif intent == "pdf_translate":
        pdf_url = req.files[0].url
        result = translate_pdf(pdf_url)

    else:
        raise ValueError("未知 intent")

    return intent, result
