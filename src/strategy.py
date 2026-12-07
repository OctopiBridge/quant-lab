import pandas as pd

def moving_average_crossover(df, short_window=20, long_window=50, cost=0.001):
    # Work on a copy so we don't accidentally mutate the original data
    df = df.copy()
    df["return"] = df["Close"].pct_change()
    
    df["ma_short"] = df["Close"].rolling(short_window).mean()
    df["ma_long"] = df["Close"].rolling(long_window).mean()
    
    # 1 when short > long, 0 otherwise
    df["signal"] = (df["ma_short"] > df["ma_long"]).astype(int)

    #Find the signal change (1 to 0, or 0 to 1)
    df["trade"] = df["signal"].diff().abs()

    raw_return = df["signal"].shift(1) * df["return"]

    #Subtract the cost only on days we trade
    friction = df["trade"].shift(1) * cost
    
    # Trade next day with today's signal
    df["strategy_return"] = raw_return - friction
    
    # Growth of $1
    df["buy_hold"] = (1 + df["return"]).cumprod()
    df["strategy"] = (1 + df["strategy_return"]).cumprod()
    
    return df