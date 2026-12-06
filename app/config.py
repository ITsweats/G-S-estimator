import os
from dotenv import load_dotenv

load_dotenv()

# Application Settings
APP_NAME = "G&S Estimator Backend"
APP_VERSION = "1.0.0"

# Metal API Configuration
METAL_API_URL = os.getenv(
    "METAL_API_URL",
    "https://api.metalpriceapi.com/v1/latest"
)
METAL_API_KEY = os.getenv("METAL_API_KEY")

# Exchange Rate API Configuration
EXCHANGE_RATE_API_URL = os.getenv("EXCHANGE_RATE_API_URL")
EXCHANGE_RATE_API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")

# Supabase Configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Default Business Rules
DEFAULT_PAYOUT_RATE = float(
    os.getenv("DEFAULT_PAYOUT_RATE", "0.93")
)
DEFAULT_CURRENCY = os.getenv("DEFAULT_CURRENCY", "USD")

# Cache Settings
PRICE_CACHE_DURATION_HOURS = int(
    os.getenv("PRICE_CACHE_DURATION_HOURS", "24")
)

# Allowed Values
SUPPORTED_METALS = ["gold", "silver"]

SUPPORTED_WEIGHT_UNITS = ["grams", "ounces", "kilos"]

SUPPORTED_CURRENCIES = ["USD", "TTD", "CAD"]