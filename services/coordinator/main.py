from fastapi import FastAPI, HTTPException
from app.services.coordinator.schemas import (
    CoordinateRequest,
    CoordinateResponse,
)
from app.services.coordinator.router import handle_request

app = FastAPI(title="Academic Translator Coordinator")


@app.post("/coordinate", response_model=CoordinateResponse)
def coordinate(req: CoordinateRequest):
    try:
        intent, result = handle_request(req)
        return {
            "intent": intent,
            "result": result,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
