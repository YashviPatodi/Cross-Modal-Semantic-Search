from optimizer import PortfolioOptimizer
import json

tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
# Use the range that includes user's dates
start = "2010-01-01"
end = "2024-01-01"

print(f"Testing Analysis for {tickers} from {start} to {end}...")
optimizer = PortfolioOptimizer(tickers, start, end)
analysis = optimizer.get_analysis()

if analysis:
    print("\nVerification Results:")
    dates = analysis["dates"]
    print(f"Total dates in tracking data: {len(dates)}")
    print(f"First date: {dates[0]}")
    print(f"Last date: {dates[-1]}")
    
    # Check specific dates reported by user
    user_dates = ["2014-06-12", "2015-04-29", "2020-08-29", "2021-05-02", "2021-04-03"]
    
    for u_date in user_dates:
        if u_date in dates:
            idx = dates.index(u_date)
            print(f"\nReport for {u_date} (Index {idx}):")
            for ticker in tickers:
                price = analysis["open_price_data"][ticker][idx]
                print(f"  {ticker}: {price}")
        else:
            # Find nearest
            nearest = min(dates, key=lambda x: abs(dates.index(x) - dates.index(min(dates, key=lambda d: abs(ord(d[0]) - ord(u_date[0])))))) 
            # Simplified nearest for script
            print(f"\n{u_date} not exactly in dates. (Backend should have it if within range)")
else:
    print("Analysis failed.")
