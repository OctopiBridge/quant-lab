import pandas as pd
import yfinance as yf
import os

def download_data(ticker="SPY", period="5y", filepath="data/spy.csv"):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df = yf.download(ticker, period=period, auto_adjust=True, progress=False)
    
    # Handle yfinance multi-index columns just in case
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    df.to_csv(filepath)
    return df

def load_data(filepath="data/spy.csv"):
    df = pd.read_csv(filepath, index_col=0, parse_dates=True)
    return df