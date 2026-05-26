from typing import Any


def normalize_string(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("Value must be a string.")

    return value.lower().strip()


def normalize_currency_code(currency: str) -> str:
    if not isinstance(currency, str):
        raise ValueError("Currency must be a string.")

    return currency.upper().strip()


def round_money(value: float) -> float:
    return round(value, 2)


def round_weight(value: float) -> float:
    return round(value, 2)


def is_positive_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and value > 0


def validate_positive_number(value: float, field_name: str) -> None:
    if not is_positive_number(value):
        raise ValueError(f"{field_name} must be greater than zero.")


def validate_allowed_value(value: str, allowed_values: list[str], field_name: str) -> None:
    normalized_value = value.lower().strip()

    if normalized_value not in allowed_values:
        raise ValueError(
            f"Invalid {field_name}. Allowed values are: {', '.join(allowed_values)}."
        )


def build_success_response(data: dict) -> dict:
    return {
        "success": True,
        "data": data,
        "error": None
    }


def build_error_response(message: str) -> dict:
    return {
        "success": False,
        "data": None,
        "error": message
    }