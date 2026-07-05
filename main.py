from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import app.prices as prices
from app.estimations import calculate_estimate
from app.prices import (get_spot_price_per_ounce_usd, 
         refresh_metal_prices,
         CACHED_EXCHANGE_RATES
)        


app = FastAPI(title="G&S Estimator API")

app = FastAPI(title="G&S Estimator API")

try:
    refresh_metal_prices()
    print("Metal prices loaded successfully.")
except Exception as e:
    print(f"Failed to load metal prices: {e}")

app.add_middleware (
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                  "https://g-s-estimator.vercel.app",
                  "https://g-s-estimator-git-main-goldandsilvercalculator.vercel.app"
                  ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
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
        return {
            "estimated_value": result["final_estimated_value"],
            "market_value": result["market_value_usd"],
            "spot_price_per_ounce": result["spot_price_per_ounce_usd"],
            "spot_price_per_gram": result["spot_price_per_gram_usd"],
            "pure_metal_weight_grams": result["pure_metal_weight_grams"],
            "currency": result["target_currency"],
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/prices")
def get_prices():
    return {
        "gold": get_spot_price_per_ounce_usd("gold"),
        "silver": get_spot_price_per_ounce_usd("silver"),
        "currency": "USD",

        "last_updated": prices.LAST_UPDATED.isoformat() 
        if prices.LAST_UPDATED else None,

    }
