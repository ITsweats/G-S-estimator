from typing import Literal
import os
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

from app.config import PRICE_CACHE_DURATION_HOURS


MetalType = Literal["gold", "silver"]
CurrencyCode = Literal["USD", "TTD", "CAD"]


DEFAULT_CURRENCY = "USD"

CACHED_METAL_PRICES_USD = {
    "gold": 3200.00,
    "silver": 40.00,
}

LAST_UPDATED = None

load_dotenv()

METAL_API_URL = os.getenv(
    "METAL_API_URL",
    "https://api.metalpriceapi.com/v1/latest"
)

METAL_API_KEY = os.getenv(
    "METAL_API_KEY"
)

print("API KEY FOUND:", METAL_API_KEY)


def refresh_metal_prices():

    global CACHED_METAL_PRICES_USD, LAST_UPDATED

    response = requests.get(
        "https://api.metalpriceapi.com/v1/latest",
        params={
            "api_key": METAL_API_KEY,
            "base": "USD",
            "currencies": "XAU,XAG"
        }
    )

    data = response.json()

    if not data.get("success"):
        raise ValueError(f"Metal price API request failed: {data}")

    rates = data["rates"]

    CACHED_METAL_PRICES_USD = {
        "gold": 1 / rates["XAU"],
        "silver": 1 / rates["XAG"]
    }

    LAST_UPDATED = datetime.now()

    return CACHED_METAL_PRICES_USD
# **These exchange rates should eventually come from an exchange-rate API or Supabase cached table.**
# **For now, these are placeholder values for testing only.**
CACHED_EXCHANGE_RATES = {
    "USD": 1.00,
    "TTD": 6.78,
    "CAD": 1.37
}


def prices_are_stale() -> bool:
    if LAST_UPDATED is None:
        return True

    return datetime.now() - LAST_UPDATED > timedelta(hours=PRICE_CACHE_DURATION_HOURS)


def refresh_prices_if_stale() -> None:
    if not prices_are_stale():
        return

    try:
        refresh_metal_prices()
    except Exception as error:
        print(f"Failed to refresh metal prices, using cached values: {error}")


def get_spot_price_per_ounce_usd(metal_type: MetalType) -> float:

    refresh_prices_if_stale()

    normalized_metal = metal_type.lower().strip()

    if normalized_metal not in CACHED_METAL_PRICES_USD:
        raise ValueError("Invalid metal type. Use gold or silver.")

    return CACHED_METAL_PRICES_USD[normalized_metal]


def get_exchange_rate(target_currency: CurrencyCode) -> float:
    normalized_currency = target_currency.upper().strip()

    if normalized_currency not in CACHED_EXCHANGE_RATES:
        raise ValueError("Invalid currency. Use USD, TTD, or CAD.")

    return CACHED_EXCHANGE_RATES[normalized_currency]


def convert_usd_to_currency(value_usd: float, target_currency: CurrencyCode) -> float:
    if value_usd < 0:
        raise ValueError("Value cannot be negative.")

    exchange_rate = get_exchange_rate(target_currency)
    return value_usd * exchange_rate


def get_all_cached_prices() -> dict:
    return {
        "base_currency": "USD",
        "prices_per_ounce": CACHED_METAL_PRICES_USD,
        "exchange_rates": CACHED_EXCHANGE_RATES,
        # **Later add last_updated from Supabase or API response.**
        "last_updated": None
    }




def refresh_exchange_rates() -> dict:
    """
    This function will eventually refresh currency exchange rates.

    External info needed:
    - **EXCHANGE_RATE_API_URL**
    - **EXCHANGE_RATE_API_KEY**
    - **API response fields for TTD and CAD**

    For now, it returns cached placeholder exchange rates.
    """

    return CACHED_EXCHANGE_RATES