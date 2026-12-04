import matplotlib.pyplot as plt
from src.data import load_data
from src.strategy import moving_average_crossover
from src.metrics import sharpe_ratio, max_drawdown

def main():
    # 1. Load data
    print("Loading data...")
    df = load_data("data/spy.csv")
    
    # 2. Run strategy
    print("Running backtest...")
    df = moving_average_crossover(df, short_window=20, long_window=50)
    
    # Drop NaNs caused by rolling windows and shifts before calculating metrics
    df_clean = df.dropna()
    
    # 3. Calculate metrics
    bh_sharpe = sharpe_ratio(df_clean["return"])
    bh_mdd = max_drawdown(df_clean["buy_hold"])
    
    st_sharpe = sharpe_ratio(df_clean["strategy_return"])
    st_mdd = max_drawdown(df_clean["strategy"])
    
    # 4. Print results
    print("\n--- Buy & Hold ---")
    print(f"Final Value:  ${df_clean['buy_hold'].iloc[-1]:.2f}")
    print(f"Sharpe Ratio: {bh_sharpe:.2f}")
    print(f"Max Drawdown: {bh_mdd:.2%}")
    
    print("\n--- MA Crossover Strategy ---")
    print(f"Final Value:  ${df_clean['strategy'].iloc[-1]:.2f}")
    print(f"Sharpe Ratio: {st_sharpe:.2f}")
    print(f"Max Drawdown: {st_mdd:.2%}")
    
    # 5. Plot
    df_clean[["buy_hold", "strategy"]].plot(
        title="Strategy vs Buy & Hold", 
        figsize=(10, 5),
        grid=True
    )
    plt.show()

if __name__ == "__main__":
    main()