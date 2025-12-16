from fastapi import FastAPI
from app.api.pdf_translate import router

app = FastAPI(title="PDF Translation Service")

app.include_router(router)
