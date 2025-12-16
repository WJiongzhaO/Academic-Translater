import requests
from app.services.coordinator.config import settings


def translate_pdf(pdf_url: str):
    resp = requests.post(
        f"{settings.PDF_SERVICE_URL}/translate",
        json={"pdf_url": pdf_url},
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()
