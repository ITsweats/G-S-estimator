
from typing import Literal
import os
import math
import boto3

from functools import lru_cache
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

MetalType = Literal["gold", "silver"]
CurrencyCode = Literal["USD", "TTD", "CAD"]

DEFAULT_CURRENCY = "USD"

PRICE_CACHE_TABLE = os.getenv("PRICE_CACHE_TABLE")

CACHE_KEY = "metal_prices"

# How frequently the backend checks DynamoDB.
MEMORY_CACHE_DURATION_SECONDS = 300

# Maximum acceptable age of stored metal prices.
MAX_PRICE_AGE_HOURS = 24

CACHED_METAL_PRICES_USD = {}

LAST_UPDATED = None
LAST_CACHE_CHECK = None

# Placeholder exchange rates.
CACHED_EXCHANGE_RATES = {
    "USD": 1.00,
    "TTD": 6.78,
    "CAD": 1.37
}


class PriceUnavailableError(Exception):
    """Raised when recent metal prices are unavailable."""
    pass


@lru_cache(maxsize=1)
def get_cache_table():
    if not PRICE_CACHE_TABLE:
        raise PriceUnavailableError(
            "Price cache table is not configured."
        )

    dynamodb = boto3.resource("dynamodb")

    return dynamodb.Table(PRICE_CACHE_TABLE)


def prices_are_stale() -> bool:
    if LAST_UPDATED is None:
        return True

    return (
        datetime.now(timezone.utc) - LAST_UPDATED
        >= timedelta(hours=MAX_PRICE_AGE_HOURS)
    )


def memory_cache_needs_refresh() -> bool:
    if LAST_CACHE_CHECK is None:
        return True

    return (
        datetime.now(timezone.utc) - LAST_CACHE_CHECK
        >= timedelta(seconds=MEMORY_CACHE_DURATION_SECONDS)
    )


def refresh_metal_prices():
    """
    Retrieve the latest stored prices from DynamoDB.

    This function never contacts MetalpriceAPI.
    """

    global LAST_UPDATED, LAST_CACHE_CHECK

    response = get_cache_table().get_item(
        Key={"cache_key": CACHE_KEY},
        ConsistentRead=True
    )

    item = response.get("Item", {})

    if not all(
        field in item
        for field in ("gold", "silver", "last_updated")
    ):
        raise PriceUnavailableError(
            "Metal prices have not been initialized."
        )

    gold = float(item["gold"])
    silver = float(item["silver"])

    if not all(
        math.isfinite(price) and price > 0
        for price in (gold, silver)
    ):
        raise PriceUnavailableError(
            "Invalid cached metal prices."
        )

    updated_at = datetime.fromtimestamp(
        int(item["last_updated"]),
        tz=timezone.utc
    )

    CACHED_METAL_PRICES_USD.update({
        "gold": gold,
        "silver": silver
    })

    LAST_UPDATED = updated_at
    LAST_CACHE_CHECK = datetime.now(timezone.utc)

    print("Metal prices loaded from DynamoDB.")

    return CACHED_METAL_PRICES_USD


def refresh_prices_if_stale() -> None:
    if (
        not memory_cache_needs_refresh()
        and not prices_are_stale()
    ):
        return

    try:
        refresh_metal_prices()

    except Exception as exc:
        print("Failed to read metal price cache.")
        print("Error type:", type(exc).__name__)

        # Continue using existing prices if they
        # are still sufficiently recent.
        if CACHED_METAL_PRICES_USD and not prices_are_stale():
            return

        raise PriceUnavailableError(
            "Recent metal prices are unavailable."
        ) from None

    if prices_are_stale():
        raise PriceUnavailableError(
            "Stored metal prices are outdated."
        )


def get_spot_price_per_ounce_usd(
    metal_type: MetalType
) -> float:

    normalized_metal = metal_type.lower().strip()

    if normalized_metal not in ("gold", "silver"):
        raise ValueError(
            "Invalid metal type. Use gold or silver."
        )

    refresh_prices_if_stale()

    return CACHED_METAL_PRICES_USD[normalized_metal]


def get_exchange_rate(
    target_currency: CurrencyCode
) -> float:

    normalized_currency = target_currency.upper().strip()

    if normalized_currency not in CACHED_EXCHANGE_RATES:
        raise ValueError(
            "Invalid currency. Use USD, TTD, or CAD."
        )

    return CACHED_EXCHANGE_RATES[normalized_currency]


def convert_usd_to_currency(
    value_usd: float,
    target_currency: CurrencyCode
) -> float:

    if value_usd < 0:
        raise ValueError("Value cannot be negative.")

    return value_usd * get_exchange_rate(target_currency)


def get_all_cached_prices() -> dict:
    refresh_prices_if_stale()

    return {
        "base_currency": "USD",
        "prices_per_ounce": CACHED_METAL_PRICES_USD,
        "exchange_rates": CACHED_EXCHANGE_RATES,
        "last_updated": (
            LAST_UPDATED.isoformat()
            if LAST_UPDATED else None
        )
    }


def refresh_exchange_rates() -> dict:
    """
    Returns placeholder exchange rates until
    a live exchange rate API is integrated.
    """

    return CACHED_EXCHANGE_RATES
