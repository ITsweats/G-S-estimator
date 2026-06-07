from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.estimations import calculate_estimate
from app.prices import get_spot_price_per_ounce_usd, CACHED_EXCHANGE_RATES


app = FastAPI(title="G&S Estimator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class EstimateRequest(BaseModel):
    metal_type: str
    weight: float
    weight_unit: str
    purity: str
    target_currency: str = "USD"


@app.get("/")
def root():
    return {"message": "G&S Estimator API is running"}


@app.post("/estimate")
def estimate(request: EstimateRequest):
    try:
        spot_price = get_spot_price_per_ounce_usd(request.metal_type)

        result = calculate_estimate(
            metal_type=request.metal_type,
            weight=request.weight,
            weight_unit=request.weight_unit,
            purity=request.purity,
            spot_price_per_ounce_usd=spot_price,
            target_currency=request.target_currency,
            exchange_rates=CACHED_EXCHANGE_RATES,
        )

        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))