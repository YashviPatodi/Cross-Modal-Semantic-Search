import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Add the backend directory to sys.path
sys.path.append(os.path.join(os.getcwd(), 'backend'))
from optimizer import PortfolioOptimizer

def debug_allocation():
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
    
    with open('debug_results.txt', 'w') as f:
        f.write(f"Debugging allocation for {tickers}...\n")
        optimizer = PortfolioOptimizer(tickers, start_date, end_date)
        
        if not optimizer.fetch_data():
            f.write("Failed to fetch data.\n")
            return

        f.write(f"Data columns in optimizer.data: {optimizer.data.columns.tolist()}\n")
        f.write(f"Original tickers list: {optimizer.tickers}\n")
        
        # Check mean returns order
        f.write(f"\nMean returns (Annualized):\n{optimizer.mean_returns.to_string()}\n")
        
        res = optimizer.maximize_sharpe()
        weights = res.x
        
        f.write("\nMax Sharpe Weights (paired with optimizer.tickers):\n")
        for t, w in zip(optimizer.tickers, weights):
            f.write(f"{t}: {w:.4f}\n")
            
        f.write("\nMax Sharpe Weights (paired with optimizer.data.columns):\n")
        for t, w in zip(optimizer.data.columns, weights):
            f.write(f"{t}: {w:.4f}\n")
            
        f.write(f"\nOptimization success: {res.success}\n")
        f.write(f"Optimization message: {res.message}\n")

if __name__ == "__main__":
    debug_allocation()
