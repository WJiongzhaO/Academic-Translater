import requests

def translate_text(text: str, source_lang: str, target_lang: str) -> str:
    resp = requests.post(
        "http://localhost:8001/translate/text",
        json={
            "text": text,
            "source_lang": source_lang,
            "target_lang": target_lang
        },
        timeout=30
    )
    data = resp.json()
    if not data.get("success"):
        raise RuntimeError(data.get("error"))
    return data["data"]["translated_text"]
