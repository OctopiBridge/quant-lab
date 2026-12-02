# quant-lab

A small research project where I'm building a backtesting engine from scratch in Python, to learn quantitative finance by implementing the core pieces myself.

## Current status

Early stage. Working so far:

- Download daily price data (Yahoo Finance via `yfinance`)
- Compute returns, daily volatility, and annualized volatility
- Baseline strategy: 20/50-day moving-average crossover, compared with buy-and-hold
- Signals are shifted one day to avoid lookahead bias

## Roadmap

- [ ] Risk metrics: Sharpe ratio, max drawdown
- [ ] Proper project structure (data, strategy, metrics modules)
- [ ] Transaction costs and slippage
- [ ] Out-of-sample testing to check for overfitting
- [ ] Pairs trading with a Kalman filter
- [ ] Monte Carlo simulation and portfolio optimization
- [ ] Simple dashboard

## Setup

```bash
git clone <your-repo-url>
cd quant-lab
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib yfinance
mkdir data
```

## Usage

```bash
python get_data.py    # downloads SPY prices to data/spy.csv
python explore.py     # return and volatility stats, price chart
python strategy.py    # moving-average strategy vs buy-and-hold
```

## Notes

- Data files are not committed. Run `get_data.py` to generate them.
- Yahoo Finance data is unofficial and for personal/educational use only.
- Backtest results are not trading advice. Past performance on historical data says little about future results.
