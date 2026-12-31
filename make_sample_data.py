"""Creates made-up 5-minute candles so the project runs without any dataset."""
import csv
import random
from datetime import date, datetime, timedelta

random.seed(42)          # same data on every run
price = 1000.0
day = date(2026, 1, 5)
days_done = 0

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["datetime", "high", "low", "close", "volume"])

    while days_done < 60:
        if day.weekday() < 5:                      # Monday to Friday
            time = datetime(day.year, day.month, day.day, 9, 15)
            for _ in range(75):                    # 09:15 to 15:25
                close = price + random.gauss(0, 2)
                high = max(price, close) + random.random()
                low = min(price, close) - random.random()
                volume = random.randint(1000, 10000)
                writer.writerow([time.strftime("%Y-%m-%d %H:%M"),
                                 round(high, 2), round(low, 2),
                                 round(close, 2), volume])
                price = close
                time += timedelta(minutes=5)
            days_done += 1
        day += timedelta(days=1)

print("Created data.csv with 60 days of made-up candles")
