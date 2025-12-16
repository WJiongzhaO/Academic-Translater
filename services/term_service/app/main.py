from fastapi import FastAPI
from app.api.term_router import router as term_router

app = FastAPI(title="Term Service")

app.include_router(term_router)
