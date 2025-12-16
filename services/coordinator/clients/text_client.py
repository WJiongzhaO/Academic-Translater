import requests
from app.services.coordinator.config import settings


def translate_text(text: str):
    resp = requests.post(
        f"{settings.TEXT_SERVICE_URL}/translate",
        json={"text": text},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()
