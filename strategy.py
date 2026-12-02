import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/spy.csv", index_col=0, parse_dates=True)