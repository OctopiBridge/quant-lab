# quant-lab

A small research project where I'm building a backtesting engine from scratch in Python, to learn quantitative finance by implementing the core pieces myself.

## Project Structure

quant-lab/
├── data/            # Local CSV files (not committed)
├── src/             # Core engine modules
│   ├── data.py      # Downloading and loading time-series data
│   ├── strategy.py  # Signal logic and friction calculations
│   └── metrics.py   # Risk metrics (Sharpe, Max Drawdown)
├── run_backtest.py  # Main entry point to run the pipeline
├── requirements.txt # Python dependencies
└── README.md 

## Current status

Early stage. Working so far:

- Download daily price data (Yahoo Finance via `yfinance`)
- Compute returns, daily volatility, and annualized volatility
- Baseline strategy: 20/50-day moving-average crossover, compared with buy-and-hold
- Signals are shifted one day to avoid lookahead bias
- **Risk metrics:** Sharpe ratio and Max Drawdown
- **Modular structure:** Refactored into reusable `data`, `strategy`, and `metrics` modules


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
source .venv/bin/activate
pip install pandas numpy matplotlib yfinance
```

## Usage

First, download the data (this automatically creates the data/ folder):
```bash
python -c "from src.data import download_data; download_data()"
```
Then, run the backtest engine:
```bash
python run_backtest.py
```

## Notes

- Data files are not committed. Run `get_data.py` to generate them.
- Yahoo Finance data is unofficial and for personal/educational use only.
- Backtest results are not trading advice. Past performance on historical data says little about future results.
