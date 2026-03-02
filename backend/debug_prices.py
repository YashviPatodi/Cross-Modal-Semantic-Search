import yfinance as yf
import pandas as pd

tickers = ["AAPL", "TSLA", "RELIANCE.NS"]
start = "1980-01-01"
end = "2024-01-01"

print(f"Downloading {tickers} from {start} to {end}...")
data = yf.download(tickers, start=start, end=end, auto_adjust=False)

for ticker in tickers:
    print(f"\n--- {ticker} ---")
    if isinstance(data.columns, pd.MultiIndex):
        ticker_data = data.xs(ticker, level=1, axis=1)
    else:
        ticker_data = data
        
    first_valid = ticker_data.dropna().index[0] if not ticker_data.dropna().empty else "None"
    print(f"First valid date: {first_valid}")
    if first_valid != "None":
        print(f"Open price on {first_valid}: {ticker_data.loc[first_valid, 'Open']}")
    
    # Check 1980 specifically
    try:
        if "1980-01-02" in ticker_data.index:
             print(f"Price on 1980-01-02: {ticker_data.loc['1980-01-02', 'Open']}")
        else:
             print("1980-01-02 not in index")
    except:
        print("Error checking 1980")
