import os
from dotenv import load_dotenv



# =========================
# Application Settings
# =========================

APP_NAME = "G&S Estimator Backend"
APP_VERSION = "1.0.0"


# =========================
# Metals API Configuration
# =========================

# **Replace with your actual metals pricing API URL**
METALS_API_URL = os.getenv("https://api.metalpriceapi.com/v1/latest")

# **Replace with your actual metals pricing API key**
METALS_API_KEY = os.getenv("ad5c3305da82158d5d700e515e39244f")


# =========================
# Exchange Rate API Configuration
# =========================

# **Replace with your actual exchange rate API URL**
EXCHANGE_RATE_API_URL = os.getenv("EXCHANGE_RATE_API_URL")

# **Replace with your actual exchange rate API key**
EXCHANGE_RATE_API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")


# =========================
# Supabase Configuration
# =========================

# **Replace with your Supabase project URL**
SUPABASE_URL = os.getenv("SUPABASE_URL")

# **Replace with your Supabase anon/service key**
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


# =========================
# Default Business Rules
# =========================

DEFAULT_PAYOUT_RATE = 0.90

DEFAULT_CURRENCY = "USD"


# =========================
# Cache Settings
# =========================

# **This can later determine how often prices refresh from APIs**
PRICE_CACHE_DURATION_HOURS = 24


# =========================
# Allowed Values
# =========================

SUPPORTED_METALS = [
    "gold",
    "silver"
]

SUPPORTED_WEIGHT_UNITS = [
    "grams",
    "ounces",
    "kilos"
]

SUPPORTED_CURRENCIES = [
    "USD",
    "TTD",
    "CAD"
]
