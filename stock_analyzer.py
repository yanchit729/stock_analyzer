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
    hist = stock.history(period="1y")
    
    # Calculate annual return
    start_price = hist['Close'].iloc[0]
    end_price = hist['Close'].iloc[-1]
    annual_return = (end_price - start_price) / start_price * 100
    
    # Calculate volatility (standard deviation of daily returns)
    daily_returns = hist['Close'].pct_change().dropna()
    volatility = daily_returns.std() * 100
    
    print(f"1-Year Return: {annual_return:.2f}%")
    print(f"Daily Volatility: {volatility:.2f}%")
    
    if volatility < 1.5:
        print("Stability: Low volatility (stable)")
    elif volatility < 2.5:
        print("Stability: Medium volatility")
    else:
        print("Stability: High volatility (risky)")
    
    return hist, daily_returns

def plot_price(ticker, hist):
    plt.figure(figsize=(12, 5))
    plt.plot(hist.index, hist['Close'], color='blue', linewidth=1.5)
    plt.title(f"{ticker} - 1 Year Price History")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

# Test
hist, daily_returns = get_stock_info("NVDA")
plot_price("NVDA", hist)