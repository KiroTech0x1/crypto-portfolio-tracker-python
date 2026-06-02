"""
Crypto Portfolio Tracker - Configuration
==========================================
Track your crypto holdings, P/L, and portfolio value in real-time.
"""

# === YOUR PORTFOLIO ===
# Add your holdings here: {"COIN": amount}
# Example: You bought 0.5 BTC, 10 ETH, 1000 DOGE
PORTFOLIO = {
    "BTC": 0.5,
    "ETH": 10,
    "SOL": 50,
    "DOGE": 10000,
    "XRP": 5000,
    "ADA": 3000,
}

# === BUY PRICES (optional, for P/L calculation) ===
# Average buy price per coin in USD
# If not set, P/L won't be calculated for that coin
BUY_PRICES = {
    "BTC": 45000,
    "ETH": 2500,
    "SOL": 100,
    "DOGE": 0.08,
    "XRP": 0.50,
    "ADA": 0.35,
}

# === DISPLAY SETTINGS ===
# Currency to display values in
DISPLAY_CURRENCY = "USD"  # USD, EUR, GBP, TRY

# Refresh interval (seconds) for live mode
REFRESH_INTERVAL = 30

# Show top N coins by value (0 = show all)
SHOW_TOP_N = 0

# === ALERT SETTINGS (optional) ===
# Price alerts: get notified when price hits target
ALERTS = {
    # "BTC": {"above": 100000, "below": 50000},
    # "ETH": {"above": 5000},
}

# === TELEGRAM NOTIFICATIONS (optional) ===
# Leave empty to disable
TELEGRAM_BOT_TOKEN = ""
TELEGRAM_CHAT_ID = ""

# === API SETTINGS ===
# Uses CoinGecko API (free, no key needed)
# Or Binance API (free, no key needed)
API_SOURCE = "binance"  # "binance" or "coingecko"
