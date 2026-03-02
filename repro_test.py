import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from optimizer import PortfolioOptimizer
import json

def test_optimization():
    tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
    start_date = "2010-01-01"
    end_date = "2026-02-27"
    
    print(f"Testing with tickers: {tickers}")
    opt = PortfolioOptimizer(tickers, start_date, end_date)
    analysis = opt.get_analysis()
    
    if analysis is None:
        print("Analysis returned None")
        return

    # Check for nulls in correlation matrix
    corr = analysis.get('correlation_matrix', [])
    has_nulls = False
    for row in corr:
        if any(v is None for v in row):
            has_nulls = True
            break
    
    print(f"Correlation matrix has nulls: {has_nulls}")
    
    # Check ML predictions
    ml = analysis.get('ml_predictions')
    if ml:
        print("ML predictions present")
    else:
        print("ML predictions missing")

    try:
        json_str = json.dumps(analysis, allow_nan=False)
        print("JSON Serialization successful!")
    except ValueError as e:
        print(f"JSON Serialization failed: {e}")
        
        # Binary search or specific key checks
        for key, value in analysis.items():
            try:
                json.dumps({key: value}, allow_nan=False)
            except ValueError:
                print(f"FAILED KEY: {key}")
                # Go deeper if dict
                if isinstance(value, dict):
                    for k, v in value.items():
                        try:
                            json.dumps({k: v}, allow_nan=False)
                        except ValueError:
                            print(f"  -> FAILED SUBKEY: {k}")

if __name__ == "__main__":
    test_optimization()
