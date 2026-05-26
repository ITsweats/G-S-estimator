from typing import Literal


MetalType = Literal["gold", "silver"]
CurrencyCode = Literal["USD", "TTD", "CAD"]


DEFAULT_CURRENCY = "USD"


# **These prices should eventually come from your metals API or Supabase cached price table.**
# **For now, these are placeholder values for testing only.**
CACHED_METAL_PRICES_USD = {
    "gold": 3350.00,
    "silver": 32.00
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