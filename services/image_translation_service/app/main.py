from fastapi import FastAPI
from app.api.image_translate import router as image_router

app = FastAPI(
    title="Image Translation Service",
    version="1.0.0",
)

app.include_router(image_router)


@app.get("/health")
def health():
    return {"status": "ok"}
