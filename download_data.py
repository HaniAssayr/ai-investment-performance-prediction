import yfinance as yf
import os

# Stocks and market benchmark
tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "SPY"]

# Download 10 years of daily data
data = yf.download(
    tickers,
    period="10y",
    interval="1d",
    auto_adjust=True
)

# Create a folder for the data
os.makedirs("data", exist_ok=True)

# Save the downloaded data
data.to_csv("data/stock_data.csv")

print("Download complete!")


