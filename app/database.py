from supabase import create_client, Client
from app.config import SUPABASE_URL, SUPABASE_KEY


def get_supabase_client() -> Client:
    """
    Creates and returns a Supabase client.

    Required external information:
    - **SUPABASE_URL must come from your Supabase project settings**
    - **SUPABASE_KEY must come from your Supabase API settings**
    """

    if not SUPABASE_URL:
        raise ValueError("Missing SUPABASE_URL environment variable.")

    if not SUPABASE_KEY:
        raise ValueError("Missing SUPABASE_KEY environment variable.")

    return create_client(SUPABASE_URL, SUPABASE_KEY)


def save_estimate(estimate_data: dict) -> dict:
    """
    Saves an estimate result to Supabase.

    Required Supabase table:
    - **estimate_logs**

    Recommended columns:
    - **id**
    - **metal_type**
    - **input_weight**
    - **weight_unit**
    - **purity**
    - **spot_price_per_ounce_usd**
    - **market_value_usd**
    - **payout_rate**
    - **estimated_value_usd**
    - **target_currency**
    - **final_estimated_value**
    - **created_at what time**
    """

    supabase = get_supabase_client()

    response = (
        supabase
        .table("estimate_logs")
        .insert(estimate_data)
        .execute()
    )

    return response.data


def get_recent_estimates(limit: int = 10) -> list:
    """
    Retrieves recent estimate logs from Supabase.
    """

    supabase = get_supabase_client()

    response = (
        supabase
        .table("estimate_logs")
        .select("*")
        .order("created_at", desc=True)
        .limit(limit)
        .execute()
    )

    return response.data


def save_cached_prices(price_data: dict) -> dict:
    """
    Saves cached metal prices to Supabase.

    Required Supabase table:
    - **cached_prices**

    Recommended columns:
    - **id**
    - **gold_price_per_ounce_usd**
    - **silver_price_per_ounce_usd**
    - **usd_to_ttd**
    - **usd_to_cad**
    - **created_at**
    """

    supabase = get_supabase_client()

    response = (
        supabase
        .table("cached_prices")
        .insert(price_data)
        .execute()
    )

    return response.data


def get_latest_cached_prices() -> dict | None:
    """
    Retrieves the most recent cached metal prices from Supabase.
    """

    supabase = get_supabase_client()

    response = (
        supabase
        .table("cached_prices")
        .select("*")
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]