import requests
from app.services.coordinator.config import settings


def query_terms(text: str):
    resp = requests.post(
        f"{settings.TERM_SERVICE_URL}/extract",
        json={"text": text},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()
