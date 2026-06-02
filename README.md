# 💰 Crypto Portfolio Tracker

A real-time cryptocurrency portfolio tracker for the terminal. Track your holdings, P/L, 24h changes, and allocation — all from a beautiful CLI dashboard. No API key needed.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Binance](https://img.shields.io/badge/Binance-API-F0B90B?logo=binance)
![License](https://img.shields.io/badge/License-MIT-green)

## 📸 Screenshots

<p align="center">
  <img src="images/1.png" width="700" alt="Portfolio Dashboard">
</p>
<p align="center">
  <img src="images/Live Mode.png" width="700" alt="Live Mode">
</p>

## ✨ Features

- 💰 **Portfolio Value** — Total value in real-time
- 📈 **Profit/Loss** — Track P/L per coin and total
- 📊 **24h Changes** — See daily price movements
- 🥧 **Allocation** — Visual allocation bar chart
- 🔄 **Live Mode** — Auto-refreshes every 30 seconds
- 📁 **CSV Export** — Export portfolio to spreadsheet
- 🆓 **No API Key** — Uses Binance/CoinGecko public APIs
- ⚡ **Fast** — Single dependency (requests)
- 🖥️ **Beautiful CLI** — Clean terminal dashboard

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/yourusername/crypto-portfolio-tracker.git
cd crypto-portfolio-tracker
```

**Windows:**
```
Double-click BUILD.bat
```

**Manual:**
```bash
pip install -r requirements.txt
```

### Configuration

Edit `config.py` with your holdings:

```python
# Your coins and amounts
PORTFOLIO = {
    "BTC": 0.5,
    "ETH": 10,
    "SOL": 50,
    "DOGE": 10000,
}

# Your average buy prices (for P/L)
BUY_PRICES = {
    "BTC": 45000,
    "ETH": 2500,
    "SOL": 100,
    "DOGE": 0.08,
}
```

### Run

**Windows:**
```
Double-click START.bat
```

**Manual:**
```bash
python main.py
```

## 📖 Modes

| Mode | Description |
|------|-------------|
| **View Once** | Calculate and display portfolio |
| **Live Mode** | Auto-refresh every 30s (configurable) |
| **Export CSV** | Save portfolio to CSV file |

## 📊 Dashboard Shows

| Column | Description |
|--------|-------------|
| Coin | Token symbol |
| Amount | Your holdings |
| Price | Current price (USD) |
| Value | Holdings × Price |
| 24h% | 24 hour change |
| P/L | Profit/Loss in USD |
| P/L% | Profit/Loss percentage |
| Alloc | Portfolio allocation % |

## 📁 Project Structure

```
crypto-portfolio-tracker/
├── main.py             # Dashboard UI & menus
├── tracker.py          # Price fetching & calculations
├── config.py           # Your portfolio & settings
├── requirements.txt    # Dependencies (just requests)
├── BUILD.bat           # Installer
├── START.bat           # Launcher
└── images/             # Screenshots
```

## ⚙️ Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `PORTFOLIO` | Example | Your coin holdings |
| `BUY_PRICES` | Example | Average buy prices |
| `REFRESH_INTERVAL` | 30 | Live mode refresh (seconds) |
| `API_SOURCE` | binance | Price API (binance/coingecko) |
| `DISPLAY_CURRENCY` | USD | Display currency |

## 🔑 Supported Coins

All coins listed on Binance (500+), including:
BTC, ETH, BNB, SOL, XRP, DOGE, ADA, AVAX, DOT, LINK, MATIC, UNI, ATOM, LTC, ARB, OP, SUI, PEPE, SHIB, and many more.

## 📈 Example Output

```
Coin     Amount         Price        Value          24h%      P/L            P/L%      Alloc
──────────────────────────────────────────────────────────────────────────────────────────────
BTC      0.5000         $67,500.00   $33,750.00     🟢+2.10%  📈+11,250.00   +50.0%    65.2%
ETH      10.0000        $3,800.00    $38,000.00     🟢+1.50%  📈+13,000.00   +52.0%    23.1%
SOL      50.0000        $145.00      $7,250.00      🔴-0.80%  📈+2,250.00    +45.0%    8.5%
DOGE     10,000         $0.1200      $1,200.00      🟢+5.20%  📈+400.00      +50.0%    3.2%

┌────────────────────────────────────────────┐
│  💼 Portfolio Value:   $      80,200.00     │
│  💵 Total Invested:    $      52,300.00     │
│  📈 Total P/L:         +$     27,900.00     │
│  📊 P/L Percentage:          +53.35%        │
└────────────────────────────────────────────┘
```

## ⚠️ Disclaimer

This tool is for tracking purposes only. It does NOT execute trades. Cryptocurrency investments carry significant risk. Always do your own research.

## 📄 License

MIT License

## ⭐ Star This Repo

If useful, give it a ⭐!
