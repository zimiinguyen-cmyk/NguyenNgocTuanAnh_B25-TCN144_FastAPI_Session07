from fastapi import FastAPI, status, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exception_handlers import http_exception_handler
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

promo_codes_db = {
    "SUMMER25": {
        "code": "SUMMER25",
        "discount_rate": 0.15,
        "max_budget": 50000000,
        "is_active": True
    },
    "WELCOME50": {
        "code": "WELCOME50",
        "discount_rate": 0.50,
        "max_budget": 10000000,
        "is_active": False
    }
}

class PromoInternal(BaseModel):
    code: str
    discount_rate: float
    max_budget: int
    is_active: bool

class PromoPublic(BaseModel):
    code: str
    discount_rate: float

@app.get("/promos/{code}", response_model=PromoPublic, status_code=status.HTTP_200_OK)
def get_promo(code: str):
    promo = promo_codes_db.get(code)
    if promo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Mã giảm giá không tồn tại")
    if promo["is_active"] == False:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Mã giảm giá đã hết hạn sử dụng")
    return promo

@app.exception_handler(HTTPException)
async def http_exception_handler_custom(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "data": None,
            "error": True,
            "message": exc.detail,
            "timestamp": str(datetime.now()),
            "path": request.url.path
        }
    )