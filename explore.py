import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/spy.csv", index_col=0, parse_dates=True)
df["return"] = df["Close"].pct_change()

print("average daily return:", df["return"].mean())
print("Daily volatility:", df["return"].std())
print("Annualized volatility:", df["return"].std() * (252 ** 0.5))

df["Close"].plot(title="SPY close")
plt.show()