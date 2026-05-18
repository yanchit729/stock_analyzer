import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def get_stock_info(ticker):
    stock = yf.Ticker(ticker)
    
    # Basic info
    info = stock.info
    print(f"Company: {info.get('longName', 'N/A')}")
    print(f"Industry: {info.get('industry', 'N/A')}")
    print(f"Description: {info.get('longBusinessSummary', 'N/A')[:200]}...")
    print()
    
    # Historical price data (1 year)
    hist = stock.history(period = "1y")
    print("Past 1 year data:")
    print(hist.head())
    
    return hist

# Test
hist = get_stock_info("NVDA")