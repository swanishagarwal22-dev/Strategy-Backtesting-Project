# Strategy Backtesting Project

Tests a simple rule on 5-minute candles: buy when the close is above VWAP,
sell when it goes below or the day ends. Costs are assumed to be 0.05% per trade.

## Run with made-up practice data
```
python3 make_sample_data.py
python3 backtest.py
```

## Run with real data (optional)
```
pip3 install yfinance
python3 download_data.py
python3 backtest.py
```

Results on made-up data say nothing about real markets. This is for learning, not trading advice.
