
import os
import time
import math
import uuid
import boto3
import requests

from decimal import Decimal
from datetime import datetime, timezone
from functools import lru_cache
from botocore.exceptions import ClientError


PRICE_CACHE_TABLE = os.environ["PRICE_CACHE_TABLE"]
METAL_API_KEY_PARAMETER = os.environ["METAL_API_KEY_PARAMETER"]

METAL_API_URL = os.getenv(
    "METAL_API_URL",
    "https://api.metalpriceapi.com/v1/latest"
)

MONTHLY_API_LIMIT = int(
    os.getenv("MONTHLY_API_LIMIT", "70")
)

CACHE_KEY = "metal_prices"

# Prevent duplicate refresh attempts within one hour.
REFRESH_COOLDOWN_SECONDS = 3600

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(PRICE_CACHE_TABLE)

ssm = boto3.client("ssm")


@lru_cache(maxsize=1)
def get_metal_api_key():
    response = ssm.get_parameter(
        Name=METAL_API_KEY_PARAMETER,
        WithDecryption=True
    )

    return response["Parameter"]["Value"]


def reserve_api_request():
    now = int(time.time())

    month = datetime.now(timezone.utc).strftime("%Y-%m")

    response = table.get_item(
        Key={"cache_key": CACHE_KEY},
        ConsistentRead=True
    )

    item = response.get("Item", {})

    request_count = (
        int(item.get("request_count", 0))
        if item.get("request_month") == month
        else 0
    )

    if request_count >= MONTHLY_API_LIMIT:
        print("Monthly API request limit reached.")
        return None

    last_attempt = int(item.get("last_attempt", 0))

    if now - last_attempt < REFRESH_COOLDOWN_SECONDS:
        print("Duplicate refresh attempt prevented.")
        return None

    token = str(uuid.uuid4())

    values = {
        ":token": token,
        ":month": month,
        ":count": request_count + 1,
        ":now": now
    }

    if "refresh_token" in item:
        condition = "refresh_token = :previous_token"
        values[":previous_token"] = item["refresh_token"]
    else:
        condition = "attribute_not_exists(refresh_token)"

    try:
        table.update_item(
            Key={"cache_key": CACHE_KEY},
            UpdateExpression=(
                "SET refresh_token = :token, "
                "request_month = :month, "
                "request_count = :count, "
                "last_attempt = :now"
            ),
            ConditionExpression=condition,
            ExpressionAttributeValues=values
        )

        print(
            f"API request reserved: "
            f"{request_count + 1}/{MONTHLY_API_LIMIT}"
        )

        return token

    except ClientError as exc:
        if (
            exc.response["Error"]["Code"]
            == "ConditionalCheckFailedException"
        ):
            print("Concurrent refresh prevented.")
            return None

        raise


def fetch_metal_prices():
    response = requests.get(
        METAL_API_URL,
        params={
            "api_key": get_metal_api_key(),
            "base": "USD",
            "currencies": "XAU,XAG"
        },
        timeout=10,
        allow_redirects=False
    )

    print("MetalpriceAPI HTTP status:", response.status_code)

    if response.status_code != 200:
        raise RuntimeError("Metal price API request failed.")

    data = response.json()

    if not data.get("success"):
        raise RuntimeError("Metal price API returned an error.")

    rates = data["rates"]

    gold = 1 / float(rates["XAU"])
    silver = 1 / float(rates["XAG"])

    if not all(
        math.isfinite(price) and price > 0
        for price in (gold, silver)
    ):
        raise RuntimeError("Invalid metal prices received.")

    return {
        "gold": gold,
        "silver": silver
    }


def save_prices(prices, token):
    updated_at = int(time.time())

    table.update_item(
        Key={"cache_key": CACHE_KEY},
        UpdateExpression=(
            "SET gold = :gold, "
            "silver = :silver, "
            "last_updated = :updated"
        ),
        ConditionExpression="refresh_token = :token",
        ExpressionAttributeValues={
            ":gold": Decimal(str(prices["gold"])),
            ":silver": Decimal(str(prices["silver"])),
            ":updated": updated_at,
            ":token": token
        }
    )

    print("Metal prices successfully saved to DynamoDB.")


def handler(event, context):
    try:
        token = reserve_api_request()

        if token is None:
            return {
                "status": "skipped",
                "message": "Refresh limit or cooldown active."
            }

        prices = fetch_metal_prices()

        save_prices(prices, token)

        return {
            "status": "success",
            "gold": prices["gold"],
            "silver": prices["silver"],
            "last_updated": datetime.now(
                timezone.utc
            ).isoformat()
        }

    except Exception as exc:
        print("Price refresh failed.")
        print("Error type:", type(exc).__name__)

        # Avoid exposing the API key through exception logs.
        raise RuntimeError(
            "Scheduled metal price refresh failed."
        ) from None
