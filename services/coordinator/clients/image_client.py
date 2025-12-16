import requests
from app.services.coordinator.config import settings


def translate_image(image_url: str):
    resp = requests.post(
        f"{settings.IMAGE_SERVICE_URL}/translate",
        json={"image_url": image_url},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()
