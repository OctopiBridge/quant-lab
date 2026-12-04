import numpy as np

def sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252):
    """Calculates the annualized Sharpe Ratio."""
    excess_returns = returns - (risk_free_rate / periods_per_year)
    if excess_returns.std() == 0:
        return 0.0
    return (excess_returns.mean() / excess_returns.std()) * np.sqrt(periods_per_year)

def max_drawdown(equity_curve):
    """Calculates the maximum peak-to-trough drop."""
    rolling_max = equity_curve.cummax()
    drawdown = equity_curve / rolling_max - 1.0
    return drawdown.min()