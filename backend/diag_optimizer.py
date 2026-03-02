from optimizer import PortfolioOptimizer
import json
import os

tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
start = "2010-01-01"
end = "2026-02-27"

print(f"DEBUG: Initializing optimizer for {tickers} from {start} to {end}")
opt = PortfolioOptimizer(tickers, start, end)
opt.fetch_data()
analysis = opt.get_analysis()

print("\nDEBUG: Results Summary")
if analysis:
    print(f"Analysis Status: Success")
    print(f"Dates length: {len(analysis['dates'])}")
    print(f"First 5 dates: {analysis['dates'][:5]}")
    print(f"Last 5 dates: {analysis['dates'][-5:]}")
    
    for t in tickers:
        raw_len = len(analysis['price_data'][t])
        open_len = len(analysis['open_price_data'][t])
        adj_len = len(analysis['adj_price_data'][t])
        print(f"Ticker {t}: RawLen={raw_len}, OpenLen={open_len}, AdjLen={adj_len}")
        if raw_len > 0:
            print(f"  First Raw: {analysis['price_data'][t][0]}, Last Raw: {analysis['price_data'][t][-1]}")
            print(f"  First Open: {analysis['open_price_data'][t][0]}, Last Open: {analysis['open_price_data'][t][-1]}")
else:
    print("Analysis Status: Failed")
