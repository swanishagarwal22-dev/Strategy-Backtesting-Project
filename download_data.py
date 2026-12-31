"""Optional: downloads real 5-minute candles of one share.
First run:  pip3 install yfinance
"""
import yfinance as yf

data = yf.Ticker("RELIANCE.NS").history(period="60d", interval="5m")

if data.empty:
    print("No data received. Check your internet and try again.")
else:
    data = data[["High", "Low", "Close", "Volume"]]
    data.columns = ["high", "low", "close", "volume"]
    data.index.name = "datetime"
    data.to_csv("data.csv", date_format="%Y-%m-%d %H:%M")
    print(f"Saved {len(data)} candles to data.csv")
