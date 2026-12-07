import matplotlib.pyplot as plt
from src.data import load_data
from src.strategy import moving_average_crossover
from src.metrics import sharpe_ratio, max_drawdown

def print_metrics(name, returns, equity_curve):
    """Helper function to calculate and print metrics cleanly."""
    sharpe = sharpe_ratio(returns)
    mdd = max_drawdown(equity_curve)
    print(f"\n--- {name} ---")
    print(f"Final Value:  ${equity_curve.iloc[-1]:.2f}")
    print(f"Sharpe Ratio: {sharpe:.2f}")
    print(f"Max Drawdown: {mdd:.2%}")

def main():
    # 1. Load data
    print("Loading data...")
    df = load_data("data/spy.csv")
    
    # 2. Run strategy (NO COSTS)
    print("Running backtest with NO costs...")
    df_free = moving_average_crossover(df, short_window=20, long_window=50, cost=0.0)
    
    # 3. Run strategy (WITH COSTS)
    print("Running backtest with 0.1% costs per trade...")
    df_real = moving_average_crossover(df, short_window=20, long_window=50, cost=0.001)
    
    # Drop NaNs for clean metrics
    df_free_clean = df_free.dropna()
    df_real_clean = df_real.dropna()
    
    # 4. Calculate and Print Metrics using our helper function
    print_metrics("Buy & Hold", df_free_clean["return"], df_free_clean["buy_hold"])
    print_metrics("MA Crossover (No Costs)", df_free_clean["strategy_return"], df_free_clean["strategy"])
    print_metrics("MA Crossover (0.1% Costs)", df_real_clean["strategy_return"], df_real_clean["strategy"])
    
    # 5. Plot 1: Strategy vs Buy & Hold (No costs)
    df_free_clean[["buy_hold", "strategy"]].plot(
        title="Strategy vs Buy & Hold (No Costs)", 
        figsize=(10, 5),
        grid=True
    )
    plt.show()
    
    # 6. Plot 2: The Impact of Friction (Costs vs No Costs)
    df_free_clean["strategy"].plot(label="No Costs", linewidth=2)
    df_real_clean["strategy"].plot(label="0.1% Costs per trade", linewidth=2)
    plt.title("The Impact of Transaction Costs (Friction)")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()