from typing import Literal


MetalType = Literal["gold", "silver"]
WeightUnit = Literal["grams", "ounces", "kilos"]
CurrencyCode = Literal["USD", "TTD", "CAD"]


GRAMS_PER_OUNCE = 28.3495
GRAMS_PER_KILO = 1000


GOLD_PURITY_MAP = {
    "10k": 10 / 24,
    "14k": 14 / 24,
    "18k": 18 / 24,
    "22k": 22 / 24,
    "24k": 24 / 24,
}


SILVER_PURITY_MAP = {
    "sterling": 0.925,
    "925": 0.925,
    "fine": 0.999,
    "999": 0.999,
    "coin": 0.900,
}


DEFAULT_PAYOUT_RATE = 0.90
# **This markdown can later come from database settings, admin settings, or business rules.**


def convert_weight_to_grams(weight: float, unit: WeightUnit) -> float:
    if weight <= 0:
        raise ValueError("Weight must be greater than zero.")

    if unit == "grams":
        return weight

    if unit == "ounces":
        return weight * GRAMS_PER_OUNCE

    if unit == "kilos":
        return weight * GRAMS_PER_KILO

    raise ValueError("Invalid weight unit.")


def get_purity_multiplier(metal_type: MetalType, purity: str) -> float:
    normalized_purity = purity.lower().strip()

    if metal_type == "gold":
        if normalized_purity not in GOLD_PURITY_MAP:
            raise ValueError("Invalid gold purity. Use 10k, 14k, 18k, 22k, or 24k.")
        return GOLD_PURITY_MAP[normalized_purity]

    if metal_type == "silver":
        if normalized_purity not in SILVER_PURITY_MAP:
            raise ValueError("Invalid silver purity. Use sterling, 925, fine, 999, or coin.")
        return SILVER_PURITY_MAP[normalized_purity]

    raise ValueError("Invalid metal type.")


def convert_spot_price_per_ounce_to_gram(spot_price_per_ounce: float) -> float:
    if spot_price_per_ounce <= 0:
        raise ValueError("Spot price must be greater than zero.")

    return spot_price_per_ounce / GRAMS_PER_OUNCE


def calculate_pure_metal_weight(weight_in_grams: float, purity_multiplier: float) -> float:
    return weight_in_grams * purity_multiplier


def calculate_market_value(
    pure_metal_weight_grams: float,
    spot_price_per_gram: float
) -> float:
    return pure_metal_weight_grams * spot_price_per_gram


def apply_payout_rate(
    value: float,
    payout_rate: float = DEFAULT_PAYOUT_RATE
) -> float:

    if payout_rate < 0 or payout_rate > 1:
        raise ValueError("Payout rate must be between 0 and 1.")

    return value * payout_rate

def convert_currency(
    value_usd: float,
    target_currency: CurrencyCode,
    exchange_rates: dict
) -> float:
    if target_currency == "USD":
        return value_usd

    # **exchange_rates should come from an exchange rate API or cached database value.**
    # **Example expected format: {"TTD": 6.78, "CAD": 1.36}**

    if target_currency not in exchange_rates:
        raise ValueError(f"Missing exchange rate for {target_currency}.")

    return value_usd * exchange_rates[target_currency]


def calculate_estimate(
    metal_type: MetalType,
    weight: float,
    weight_unit: WeightUnit,
    purity: str,
    spot_price_per_ounce_usd: float,
    target_currency: CurrencyCode = "USD",
    exchange_rates: dict | None = None,
    payout_rate: float = DEFAULT_PAYOUT_RATE
) -> dict:
    """
    Main calculation function.

    Required external information:
    - **spot_price_per_ounce_usd should come from the metals pricing API or cached database price.**
    - **exchange_rates should come from an exchange rate API or cached database value if currency is not USD.**
    """

    if exchange_rates is None:
        exchange_rates = {}

    weight_in_grams = convert_weight_to_grams(weight, weight_unit)
    purity_multiplier = get_purity_multiplier(metal_type, purity)
    pure_metal_weight_grams = calculate_pure_metal_weight(
        weight_in_grams,
        purity_multiplier
    )

    spot_price_per_gram_usd = convert_spot_price_per_ounce_to_gram(
        spot_price_per_ounce_usd
    )

    market_value_usd = calculate_market_value(
        pure_metal_weight_grams,
        spot_price_per_gram_usd
    )

    estimated_value_usd = apply_payout_rate(

        market_value_usd,

        payout_rate

)
    final_value = convert_currency(
        estimated_value_usd,
        target_currency,
        exchange_rates
    )

    return {
        "metal_type": metal_type,
        "input_weight": weight,
        "weight_unit": weight_unit,
        "weight_in_grams": round(weight_in_grams, 2),
        "purity": purity,
        "purity_multiplier": round(purity_multiplier, 4),
        "pure_metal_weight_grams": round(pure_metal_weight_grams, 2),
        "spot_price_per_ounce_usd": round(spot_price_per_ounce_usd, 2),
        "spot_price_per_gram_usd": round(spot_price_per_gram_usd, 2),
        "market_value_usd": round(market_value_usd, 2),
        "payout_rate": payout_rate,
        "estimated_value_usd": round(estimated_value_usd, 2),
        "target_currency": target_currency,
        "final_estimated_value": round(final_value, 2)
    }# **This markdown can later come from database settings, admin settings, or business rules.**


def convert_weight_to_grams(weight: float, unit: WeightUnit) -> float:
    if weight <= 0:
        raise ValueError("Weight must be greater than zero.")

    if unit == "grams":
        return weight

    if unit == "ounces":
        return weight * GRAMS_PER_OUNCE

    if unit == "kilos":
        return weight * GRAMS_PER_KILO

    raise ValueError("Invalid weight unit.")


def get_purity_multiplier(metal_type: MetalType, purity: str) -> float:
    normalized_purity = purity.lower().strip()

    if metal_type == "gold":
        if normalized_purity not in GOLD_PURITY_MAP:
            raise ValueError("Invalid gold purity. Use 10k, 14k, 18k, 22k, or 24k.")
        return GOLD_PURITY_MAP[normalized_purity]

    if metal_type == "silver":
        if normalized_purity not in SILVER_PURITY_MAP:
            raise ValueError("Invalid silver purity. Use sterling, 925, fine, 999, or coin.")
        return SILVER_PURITY_MAP[normalized_purity]

    raise ValueError("Invalid metal type.")


def convert_spot_price_per_ounce_to_gram(spot_price_per_ounce: float) -> float:
    if spot_price_per_ounce <= 0:
        raise ValueError("Spot price must be greater than zero.")

    return spot_price_per_ounce / GRAMS_PER_OUNCE


def calculate_pure_metal_weight(weight_in_grams: float, purity_multiplier: float) -> float:
    return weight_in_grams * purity_multiplier


def calculate_market_value(
    pure_metal_weight_grams: float,
    spot_price_per_gram: float
) -> float:
    return pure_metal_weight_grams * spot_price_per_gram


def apply_markdown(value: float, markdown_rate: float = DEFAULT_MARKDOWN_RATE) -> float:
    if markdown_rate < 0 or markdown_rate > 1:
        raise ValueError("Markdown rate must be between 0 and 1.")

    return value * (1 - markdown_rate)


def convert_currency(
    value_usd: float,
    target_currency: CurrencyCode,
    exchange_rates: dict
) -> float:
    if target_currency == "USD":
        return value_usd

    # **exchange_rates should come from an exchange rate API or cached database value.**
    # **Example expected format: {"TTD": 6.78, "CAD": 1.36}**

    if target_currency not in exchange_rates:
        raise ValueError(f"Missing exchange rate for {target_currency}.")

    return value_usd * exchange_rates[target_currency]


def calculate_estimate(
    metal_type: MetalType,
    weight: float,
    weight_unit: WeightUnit,
    purity: str,
    spot_price_per_ounce_usd: float,
    target_currency: CurrencyCode = "USD",
    exchange_rates: dict | None = None,
    markdown_rate: float = DEFAULT_MARKDOWN_RATE
) -> dict:
    """
    Main calculation function.

    Required external information:
    - **spot_price_per_ounce_usd should come from the metals pricing API or cached database price.**
    - **exchange_rates should come from an exchange rate API or cached database value if currency is not USD.**
    """

    if exchange_rates is None:
        exchange_rates = {}

    weight_in_grams = convert_weight_to_grams(weight, weight_unit)
    purity_multiplier = get_purity_multiplier(metal_type, purity)
    pure_metal_weight_grams = calculate_pure_metal_weight(
        weight_in_grams,
        purity_multiplier
    )

    spot_price_per_gram_usd = convert_spot_price_per_ounce_to_gram(
        spot_price_per_ounce_usd
    )

    market_value_usd = calculate_market_value(
        pure_metal_weight_grams,
        spot_price_per_gram_usd
    )

    estimated_value_usd = apply_markdown(
        market_value_usd,
        markdown_rate
    )

    final_value = convert_currency(
        estimated_value_usd,
        target_currency,
        exchange_rates
    )

    return {
        "metal_type": metal_type,
        "input_weight": weight,
        "weight_unit": weight_unit,
        "weight_in_grams": round(weight_in_grams, 2),
        "purity": purity,
        "purity_multiplier": round(purity_multiplier, 4),
        "pure_metal_weight_grams": round(pure_metal_weight_grams, 2),
        "spot_price_per_ounce_usd": round(spot_price_per_ounce_usd, 2),
        "spot_price_per_gram_usd": round(spot_price_per_gram_usd, 2),
        "market_value_usd": round(market_value_usd, 2),
        "markdown_rate": markdown_rate,
        "estimated_value_usd": round(estimated_value_usd, 2),
        "target_currency": target_currency,
        "final_estimated_value": round(final_value, 2)
    }