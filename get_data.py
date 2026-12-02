import yfinance as yf

df = yf.download("SPY", period="5y", auto_adjust=True)
df.columns = df.columns.get_level_values(0)
df.to_csv("data/spy.csv")
print(df.head())
print(df.tail())