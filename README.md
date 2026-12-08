# quant-lab

A small research project where I'm building a backtesting engine from scratch in Python, to learn quantitative finance by implementing the core pieces myself.

## Project Structure

```text
quant-lab/
├── data/              # Local CSV files (not committed)
├── src/               # Core engine modules
│   ├── data.py        # Downloading and loading time-series data
│   ├── strategy.py    # Signal logic and friction calculations
│   └── metrics.py     # Risk metrics (Sharpe, Max Drawdown)
├── run_backtest.py    # Main entry point to run the pipeline
├── requirements.txt   # Python dependencies
└── README.md
```

## Methodology & Assumptions

- **Data source:** Yahoo Finance via `yfinance` (unofficial, for educational use). Prices are auto-adjusted for splits and dividends.
- **Timeframe:** Daily SPY data from 2019-01-01 to 2024-12-31, split into an in-sample period (2019-2022) and an out-of-sample period (2023-2024). Fixed dates keep results reproducible.
- **Execution:** Signals are shifted by one day to prevent lookahead bias (trades execute at the next day's close based on today's signal).
- **Friction:** A flat 0.1% (10 bps) transaction cost is applied per trade to simulate slippage and commissions.
- **Metrics:** Sharpe ratio assumes a risk-free rate of 0% and 252 trading days per year.
- **Warm-up:** The first ~50 days of each period are dropped while the 50-day moving average fills in, so each backtest effectively starts around March. Both curves are rebased to $1 at that point.

## Results: 20/50 MA Crossover on SPY

> The goal of this project is to build a rigorous testing engine, not to find a magic strategy. The results below show how the engine evaluates a simple strategy against a benchmark.

### In-Sample vs. Out-of-Sample

Final value is growth of $1.

| Period | Market Regime | Strategy Final Value | Buy & Hold Final Value | Strategy Sharpe | Buy & Hold Sharpe | Strategy Max DD | Buy & Hold Max DD |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **In-Sample (2019-2022)** | Mixed (2020 crash, 2021 rally, 2022 bear) | $1.16 | $1.45 | 0.34 | 0.54 | -25.96% | -33.72% |
| **Out-of-Sample (2023-2024)** | Bull | $1.30 | $1.55 | 1.45 | 2.01 | -8.41% | -9.97% |

### Market Regimes

The two periods behave differently, which makes them a useful comparison for a trend-following strategy.

**Mixed market (in-sample, 2019-2022):** This period includes the sharp 2020 COVID crash and rebound, a strong 2021 rally and the 2022 bear market. The strategy trailed buy-and-hold on return and Sharpe ratio (0.34 vs. 0.54), but its max drawdown was smaller (-25.96% vs. -33.72%). The equity curve shows why: the strategy sat out much of the 2020 crash, but it also missed part of the V-shaped recovery, and through 2022 it kept stepping down in a choppy, falling market, the classic **whipsaw** problem.

**Bull market (out-of-sample, 2023-2024):** Both finished well above $1, but the strategy captured only part of the gain, with a Sharpe of 1.45 vs. 2.01. The crossover is a **lagging** indicator: it stayed in cash through a stretch of late 2023 and re-entered after prices had already moved. Its drawdown was slightly smaller (-8.41% vs. -9.97%).

| Regime | Return vs. Buy & Hold | Sharpe vs. Buy & Hold | Drawdown vs. Buy & Hold |
| :--- | :--- | :--- | :--- |
| Mixed (2019-2022) | Lower | Lower | Smaller |
| Bull (2023-2024) | Lower | Lower | Slightly smaller |

### Conclusion

The 20/50 MA crossover did not beat buy-and-hold in either period on return or Sharpe ratio. Its one consistent benefit was smaller drawdowns, which is a trade-off rather than an edge: it gave up return for lower risk. On a broad, upward-drifting index like SPY, simple trend-following looks inefficient on a risk-adjusted basis.

### Limitations

- Only one asset (SPY), one strategy and one parameter set (20/50) were tested.
- No parameters were optimized, so the in-sample/out-of-sample split works more as a regime comparison than a true overfitting test.
- Results come from two windows only, so they are weak evidence either way.

## Roadmap

- [x] Risk metrics: Sharpe ratio, max drawdown
- [x] Proper project structure (data, strategy, metrics modules)
- [x] Transaction costs and slippage
- [x] Out-of-sample testing to check for overfitting
- [ ] Multi-asset data pipeline (SPY, GLD, TLT, BTC-USD)
- [ ] Pairs trading with a Kalman filter
- [ ] Monte Carlo simulation and portfolio optimization
- [ ] Simple dashboard

## Setup

```bash
git clone https://github.com/OctopiBridge/quant-lab.git
cd quant-lab
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

First, download the data (this automatically creates the `data/` folder):

```bash
python -c "from src.data import download_data; download_data()"
```

Then run the backtest engine:

```bash
python run_backtest.py
```

## Notes

- Data files are not committed. Run the download command above to generate them.
- Yahoo Finance data is unofficial and for personal/educational use only.
- Backtest results are not trading advice. Past performance on historical data says little about future results.
