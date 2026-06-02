"""
Crypto Portfolio Tracker - Core Engine
========================================
Fetches live prices and calculates portfolio value, P/L, allocation.
"""

import requests
import time
from config import PORTFOLIO, BUY_PRICES, API_SOURCE, DISPLAY_CURRENCY


# === PRICE FETCHING ===

def get_prices_binance(symbols):
    """Fetch current prices from Binance API (free, no key)."""
    prices = {}
    
    try:
        url = "https://api.binance.com/api/v3/ticker/price"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            all_prices = response.json()
            price_map = {item["symbol"]: float(item["price"]) for item in all_prices}
            
            for symbol in symbols:
                pair = f"{symbol}USDT"
                if pair in price_map:
                    prices[symbol] = price_map[pair]
                elif symbol == "USDT":
                    prices[symbol] = 1.0
    except Exception as e:
        print(f"[ERROR] Binance API: {e}")
    
    return prices


def get_prices_coingecko(symbols):
    """Fetch current prices from CoinGecko API (free, no key)."""
    # CoinGecko uses full names, map common ones
    coin_ids = {
        "BTC": "bitcoin", "ETH": "ethereum", "BNB": "binancecoin",
        "SOL": "solana", "XRP": "ripple", "DOGE": "dogecoin",
        "ADA": "cardano", "AVAX": "avalanche-2", "DOT": "polkadot",
        "LINK": "chainlink", "MATIC": "matic-network", "UNI": "uniswap",
        "ATOM": "cosmos", "LTC": "litecoin", "TRX": "tron",
        "NEAR": "near", "APT": "aptos", "ARB": "arbitrum",
        "OP": "optimism", "SUI": "sui", "PEPE": "pepe",
        "SHIB": "shiba-inu", "FIL": "filecoin", "INJ": "injective-protocol",
    }
    
    prices = {}
    ids_to_fetch = []
    symbol_to_id = {}
    
    for symbol in symbols:
        coin_id = coin_ids.get(symbol, symbol.lower())
        ids_to_fetch.append(coin_id)
        symbol_to_id[coin_id] = symbol
    
    try:
        ids_str = ",".join(ids_to_fetch)
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={ids_str}&vs_currencies=usd&include_24hr_change=true"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            for coin_id, price_data in data.items():
                symbol = symbol_to_id.get(coin_id, coin_id.upper())
                prices[symbol] = price_data.get("usd", 0)
    except Exception as e:
        print(f"[ERROR] CoinGecko API: {e}")
    
    return prices


def get_prices(symbols):
    """Fetch prices from configured API source."""
    if API_SOURCE == "coingecko":
        return get_prices_coingecko(symbols)
    return get_prices_binance(symbols)


# === 24H CHANGE ===

def get_24h_changes(symbols):
    """Get 24h price change percentages from Binance."""
    changes = {}
    
    try:
        url = "https://api.binance.com/api/v3/ticker/24hr"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            change_map = {item["symbol"]: float(item["priceChangePercent"]) for item in data}
            
            for symbol in symbols:
                pair = f"{symbol}USDT"
                if pair in change_map:
                    changes[symbol] = change_map[pair]
    except:
        pass
    
    return changes


# === PORTFOLIO CALCULATIONS ===

def calculate_portfolio():
    """
    Calculate full portfolio data.
    
    Returns:
        dict with portfolio data, totals, P/L
    """
    symbols = list(PORTFOLIO.keys())
    prices = get_prices(symbols)
    changes = get_24h_changes(symbols)
    
    holdings = []
    total_value = 0
    total_invested = 0
    total_pnl = 0
    
    for symbol, amount in PORTFOLIO.items():
        price = prices.get(symbol, 0)
        value = amount * price
        change_24h = changes.get(symbol, 0)
        
        # P/L calculation
        buy_price = BUY_PRICES.get(symbol)
        if buy_price:
            invested = amount * buy_price
            pnl = value - invested
            pnl_percent = ((price - buy_price) / buy_price * 100) if buy_price > 0 else 0
            total_invested += invested
            total_pnl += pnl
        else:
            invested = 0
            pnl = 0
            pnl_percent = 0
        
        total_value += value
        
        holdings.append({
            "symbol": symbol,
            "amount": amount,
            "price": price,
            "value": value,
            "change_24h": change_24h,
            "buy_price": buy_price,
            "invested": invested,
            "pnl": pnl,
            "pnl_percent": pnl_percent,
        })
    
    # Sort by value (highest first)
    holdings.sort(key=lambda x: x["value"], reverse=True)
    
    # Calculate allocation percentages
    for h in holdings:
        h["allocation"] = (h["value"] / total_value * 100) if total_value > 0 else 0
    
    # Total P/L
    total_pnl_percent = ((total_value - total_invested) / total_invested * 100) if total_invested > 0 else 0
    
    return {
        "holdings": holdings,
        "total_value": total_value,
        "total_invested": total_invested,
        "total_pnl": total_pnl,
        "total_pnl_percent": total_pnl_percent,
        "num_coins": len(holdings),
    }


def format_number(num, decimals=2):
    """Format number with commas."""
    if abs(num) >= 1000000:
        return f"${num/1000000:,.{decimals}f}M"
    elif abs(num) >= 1000:
        return f"${num:,.{decimals}f}"
    elif abs(num) >= 1:
        return f"${num:.{decimals}f}"
    else:
        return f"${num:.6f}"


def format_pnl(value):
    """Format P/L with color indicator."""
    if value >= 0:
        return f"+${value:,.2f}"
    return f"-${abs(value):,.2f}"
