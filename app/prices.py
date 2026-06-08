from typing import Literal
import os
import requests
from dotenv import load_dotenv


MetalType = Literal["gold", "silver"]
CurrencyCode = Literal["USD", "TTD", "CAD"]


DEFAULT_CURRENCY = "USD"

CACHED_METAL_PRICES_USD = {
    "gold": 3200.00,
    "silver": 40.00,
}

load_dotenv()

METAL_API_URL = os.getenv(
    "METAL_API_URL",
    "https://api.metalpriceapi.com/v1/latest"
)

METAL_API_KEY = os.getenv(
    "METAL_API_KEY",
    "ad5c3305da82158d5d700e515e39244f"
)


def refresh_metal_prices():

    global CACHED_METAL_PRICES_USD

    response = requests.get(
        "https://api.metalpriceapi.com/v1/latest",
        params={
            "api_key": "ad5c3305da82158d5d700e515e39244f",
            "base": "USD",
            "currencies": "XAU,XAG"
        }
    )

    data = response.json()

    if not data.get("success"):
        raise ValueError("Metal price API request failed.")

    rates = data["rates"]

    CACHED_METAL_PRICES_USD = {
        "gold": 1 / rates["XAU"],
        "silver": 1 / rates["XAG"]
    }
# **These exchange rates should eventually come from an exchange-rate API or Supabase cached table.**
# **For now, these are placeholder values for testing only.**
CACHED_EXCHANGE_RATES = {
    "USD": 1.00,
    "TTD": 6.78,
    "CAD": 1.37
}


def get_spot_price_per_ounce_usd(metal_type: MetalType) -> float:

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


def refresh_metal_prices() -> dict:
    """
    This function will eventually refresh prices from an external metals API.

    External info needed:
    - **METALS_API_URL**
    - **METALS_API_KEY**
    - **API response field for gold price**
    - **API response field for silver price**

    For now, it returns cached placeholder prices.
    """

    return CACHED_METAL_PRICES_USD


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