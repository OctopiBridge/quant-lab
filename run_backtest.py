import matplotlib.pyplot as plt
from src.data import load_data
from src.strategy import moving_average_crossover
from src.metrics import sharpe_ratio, max_drawdown

def main():
    print("Loading data...")
    df = load_data("data/spy.csv")
    
    # Split the data into Train (In-Sample) and Test (Out-of-Sample)
    # We use string slicing on the datetime index. 
    train_data = df.loc["2019":"2022"]
    test_data = df.loc["2023":"2024"]
    
    print("Running In-Sample (Training) Backtest...")
    df_train = moving_average_crossover(train_data, short_window=20, long_window=50, cost=0.001)
    
    print("Running Out-of-Sample (Testing) Backtest...")
    df_test = moving_average_crossover(test_data, short_window=20, long_window=50, cost=0.001)

    def rebase(df_clean):
        df_clean = df_clean.copy() 
        for col in ["buy_hold", "strategy"]:
            df_clean[col] = df_clean[col] / df_clean[col].iloc[0]
        return df_clean

    # Drop NaNs
    df_train_clean = rebase(df_train.dropna())
    df_test_clean = rebase(df_test.dropna())
    
    # Print Metrics for both periods
    print_metrics("--- IN-SAMPLE (2019-2022) ---", df_train_clean)
    print_metrics("--- OUT-OF-SAMPLE (2023-2024) ---", df_test_clean)
    
    # Plot the results
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    
    df_train_clean[["buy_hold", "strategy"]].plot(
        ax=axes[0], title="In-Sample (Training)", grid=True
    )
    df_test_clean[["buy_hold", "strategy"]].plot(
        ax=axes[1], title="Out-of-Sample (Testing)", grid=True
    )
    
    plt.tight_layout()
    plt.show()

def print_metrics(name, df_clean):
    """Helper function to print metrics for a specific dataframe."""
    bh_sharpe = sharpe_ratio(df_clean["return"])
    bh_mdd = max_drawdown(df_clean["buy_hold"])
    st_sharpe = sharpe_ratio(df_clean["strategy_return"])
    st_mdd = max_drawdown(df_clean["strategy"])
    
    print(f"\n{name}")
    print(f"Buy & Hold -> Final: ${df_clean['buy_hold'].iloc[-1]:.2f} | Sharpe: {bh_sharpe:.2f} | MDD: {bh_mdd:.2%}")
    print(f"Strategy   -> Final: ${df_clean['strategy'].iloc[-1]:.2f} | Sharpe: {st_sharpe:.2f} | MDD: {st_mdd:.2%}")

if __name__ == "__main__":
    main()