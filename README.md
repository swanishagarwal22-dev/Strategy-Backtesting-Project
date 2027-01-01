# Strategy Backtesting Project

A Python backtester for an intraday VWAP rule on 5-minute candles: buy when the close is above VWAP, sell when it falls below, when the 0.3% stop-loss is hit or when the day ends. Cost is assumed to be 0.05% per trade.

## Results on made-up data
- Trades: 290
- Winning trades: 16.6%
- Average win: +0.979%, average loss: -0.267%
- Sum of results: -17.66%

![Running total of results](results.png)

## What I learned
- Costs had a big effect: without them the total was -3.16%.
- The average win was not large enough to make up for the frequent losses.
- A 0.3% stop-loss did not change the result, and 0.1% made it worse.

## How to run
```
python3 -m pip install matplotlib
python3 make_sample_data.py
python3 backtest.py
```

These results come from random data and say nothing about real markets. This is not trading advice.