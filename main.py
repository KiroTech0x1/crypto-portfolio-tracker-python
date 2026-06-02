"""
Crypto Portfolio Tracker - Main
=================================
Beautiful terminal dashboard showing your crypto portfolio.
Real-time prices, P/L, allocation, and 24h changes.
"""

import os
import sys
import time
from datetime import datetime
from tracker import calculate_portfolio, format_number, format_pnl
from config import REFRESH_INTERVAL, PORTFOLIO


def clear_screen():
    """Clear terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def print_header():
    """Print dashboard header."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"""
╔══════════════════════════════════════════════════════════════════════╗
║                  💰 CRYPTO PORTFOLIO TRACKER                        ║
║                      {now}                       ║
╚══════════════════════════════════════════════════════════════════════╝
""")


def print_portfolio(data):
    """Print portfolio table."""
    holdings = data["holdings"]
    
    # Table header
    print(f"{'Coin':<8} {'Amount':<14} {'Price':<12} {'Value':<14} {'24h%':<9} {'P/L':<14} {'P/L%':<9} {'Alloc':<7}")
    print("─" * 90)
    
    # Holdings
    for h in holdings:
        symbol = h["symbol"]
        amount = h["amount"]
        price = h["price"]
        value = h["value"]
        change = h["change_24h"]
        pnl = h["pnl"]
        pnl_pct = h["pnl_percent"]
        alloc = h["allocation"]
        
        # Format amount
        if amount >= 1000:
            amt_str = f"{amount:,.0f}"
        elif amount >= 1:
            amt_str = f"{amount:.4f}"
        else:
            amt_str = f"{amount:.6f}"
        
        # Format price
        if price >= 1000:
            price_str = f"${price:,.2f}"
        elif price >= 1:
            price_str = f"${price:.4f}"
        else:
            price_str = f"${price:.6f}"
        
        # Format value
        value_str = f"${value:,.2f}"
        
        # 24h change
        change_str = f"{change:+.2f}%" if change else "N/A"
        
        # P/L
        if h["buy_price"]:
            pnl_str = f"{'+' if pnl >= 0 else ''}{pnl:,.2f}"
            pnl_pct_str = f"{pnl_pct:+.1f}%"
        else:
            pnl_str = "N/A"
            pnl_pct_str = "N/A"
        
        # Allocation
        alloc_str = f"{alloc:.1f}%"
        
        # Color indicators
        change_icon = "🟢" if change >= 0 else "🔴"
        pnl_icon = "📈" if pnl >= 0 else "📉"
        
        print(f"{symbol:<8} {amt_str:<14} {price_str:<12} {value_str:<14} {change_icon}{change_str:<8} {pnl_icon}{pnl_str:<13} {pnl_pct_str:<9} {alloc_str:<7}")
    
    print("─" * 90)


def print_summary(data):
    """Print portfolio summary."""
    total_value = data["total_value"]
    total_invested = data["total_invested"]
    total_pnl = data["total_pnl"]
    total_pnl_pct = data["total_pnl_percent"]
    
    pnl_emoji = "📈" if total_pnl >= 0 else "📉"
    
    print(f"""
┌────────────────────────────────────────────┐
│  💼 Portfolio Value:   ${total_value:>14,.2f}     │
│  💵 Total Invested:    ${total_invested:>14,.2f}     │
│  {pnl_emoji} Total P/L:          {format_pnl(total_pnl):>14}     │
│  📊 P/L Percentage:    {total_pnl_pct:>+13.2f}%     │
│  🪙 Coins Tracked:     {data['num_coins']:>14}     │
└────────────────────────────────────────────┘
""")


def print_allocation_bar(data):
    """Print visual allocation bar."""
    holdings = data["holdings"]
    bar_width = 50
    
    print("📊 Allocation:")
    print()
    
    for h in holdings[:8]:  # Top 8
        symbol = h["symbol"]
        alloc = h["allocation"]
        bar_length = int(alloc / 100 * bar_width)
        bar = "█" * bar_length + "░" * (bar_width - bar_length)
        print(f"  {symbol:<6} [{bar}] {alloc:.1f}%")
    
    print()


def run_once():
    """Run portfolio calculation once and display."""
    clear_screen()
    print_header()
    
    print("  ⏳ Fetching live prices...\n")
    data = calculate_portfolio()
    
    clear_screen()
    print_header()
    print_portfolio(data)
    print_summary(data)
    print_allocation_bar(data)
    
    return data


def run_live():
    """Run in live mode with auto-refresh."""
    print("\n🔄 Live mode enabled. Refreshing every", REFRESH_INTERVAL, "seconds.")
    print("   Press Ctrl+C to exit.\n")
    time.sleep(2)
    
    try:
        while True:
            data = run_once()
            print(f"\n  🔄 Next refresh in {REFRESH_INTERVAL}s... (Ctrl+C to exit)")
            time.sleep(REFRESH_INTERVAL)
    except KeyboardInterrupt:
        print("\n\n  👋 Goodbye!")
        sys.exit(0)


def main():
    """Main entry point."""
    if not PORTFOLIO:
        print("❌ No coins in portfolio! Edit config.py to add your holdings.")
        return
    
    print("""
    ╔══════════════════════════════════════════╗
    ║                                          ║
    ║   💰 Crypto Portfolio Tracker            ║
    ║   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
    ║                                          ║
    ║   [1] View Portfolio (one time)          ║
    ║   [2] Live Mode (auto-refresh)           ║
    ║   [3] Export to CSV                      ║
    ║                                          ║
    ╚══════════════════════════════════════════╝
    """)
    
    choice = input("  Select [1/2/3]: ").strip()
    
    if choice == "1":
        run_once()
        input("\n  Press Enter to exit...")
    elif choice == "2":
        run_live()
    elif choice == "3":
        export_csv()
    else:
        run_once()
        input("\n  Press Enter to exit...")


def export_csv():
    """Export portfolio to CSV file."""
    data = calculate_portfolio()
    
    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, "w") as f:
        f.write("Coin,Amount,Price,Value,24h_Change%,P/L,P/L%,Allocation%\n")
        for h in data["holdings"]:
            f.write(f"{h['symbol']},{h['amount']},{h['price']:.6f},{h['value']:.2f},"
                    f"{h['change_24h']:.2f},{h['pnl']:.2f},{h['pnl_percent']:.2f},{h['allocation']:.2f}\n")
        f.write(f"\nTOTAL,,,,{data['total_value']:.2f},{data['total_pnl']:.2f},{data['total_pnl_percent']:.2f},100\n")
    
    print(f"\n  ✅ Exported to {filename}")
    input("\n  Press Enter to exit...")


if __name__ == "__main__":
    main()
