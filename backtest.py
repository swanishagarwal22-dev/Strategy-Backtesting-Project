"""Buy when the close is above VWAP, sell when it goes below or the day ends."""
import csv
import matplotlib.pyplot as plt
COST_PERCENT = 0.05      # assumed cost per completed trade (brokerage + slippage)
STOP_LOSS_PERCENT = 0.3
trade_log = []


def load_days(filename):
    """Read the CSV and group the candles by date."""
    days = {}
    with open(filename) as file:
        for row in csv.DictReader(file):
            day = row["datetime"].split()[0]
            days.setdefault(day, []).append(row)
    return days


def backtest_day(candles):
    """Return the percentage result of every trade in one day."""
    total_price_volume = 0
    total_volume = 0
    buy_price = None              # None means we don't own it
    results = []

    for number, row in enumerate(candles):
        high = float(row["high"])
        low = float(row["low"])
        close = float(row["close"])
        volume = float(row["volume"])

        total_price_volume += (high + low + close) / 3 * volume
        total_volume += volume
        if total_volume == 0:
            continue
        vwap = total_price_volume / total_volume
        # Intraday rule: close any open trade on the day's last candle
        last_candle = number == len(candles) - 1
        stop_hit = (buy_price is not None and
                    (buy_price - close) / buy_price * 100 >= STOP_LOSS_PERCENT)
        # Buy only if we don't own it; sell only if we do
        if buy_price is None and close > vwap and not last_candle:
            buy_price = close
            buy_time = row["datetime"]
        elif buy_price is not None and (close < vwap or last_candle or stop_hit):
            change = (close - buy_price) / buy_price * 100
            results.append(change - COST_PERCENT)
            trade_log.append([buy_time, buy_price, row["datetime"], close,
                              round(change - COST_PERCENT, 3)])
            buy_price = None


    return results


def main():
    trades = []
    for candles in load_days("data.csv").values():
        trades += backtest_day(candles)

    if not trades:
        print("No trades found")
        return

    wins = sum(1 for result in trades if result > 0)
    winning = [result for result in trades if result > 0]
    losing = [result for result in trades if result <= 0]
    print(f"Trades:           {len(trades)}")
    print(f"Winning trades:   {wins} ({wins / len(trades) * 100:.1f}%)")
    print(f"Average trade:    {sum(trades) / len(trades):+.3f}%")
    print(f"Sum of results:   {sum(trades):+.2f}%")
    if winning:
        print(f"Average win:      {sum(winning) / len(winning):+.3f}%")
    if losing:
        print(f"Average loss:     {sum(losing) / len(losing):+.3f}%")
        with open("trades.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["buy_time", "buy_price", "sell_time", "sell_price", "result_percent"])
            writer.writerows(trade_log)
    print("Saved trades to trades.csv")
    total = 0
    running = []
    for result in trades:
        total += result
        running.append(total)

    plt.plot(running)
    plt.title("VWAP strategy on made-up data")
    plt.xlabel("Trade number")
    plt.ylabel("Sum of results (%)")
    plt.savefig("results.png")
    print("Saved chart to results.png")

main()
