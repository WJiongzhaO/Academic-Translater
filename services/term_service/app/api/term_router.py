from fastapi import APIRouter
from app.schemas.term import TermRequest, TermResponse
from app.services.term_service import extract_and_calibrate_terms

router = APIRouter(prefix="/terms", tags=["Terms"])


@router.post("/extract", response_model=TermResponse)
def extract_terms_api(req: TermRequest):
    terms = extract_and_calibrate_terms(req.text)
    return {"terms": terms}
