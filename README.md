# my_algo/README.md

## Project Overview

This project is a production-ready, scalable Python software for backtesting spot trading strategies on Binance using BTCUSDT 1h candles. It fetches historical data, applies technical analysis (EMA crossovers), generates buy/sell signals, executes trades with realistic fees/slippage, and computes performance metrics. Visualization is provided via matplotlib.

### Main Technologies

- Python
- pandas
- numpy
- python-binance
- ta
- matplotlib

### Project Structure

- data.py: Data fetching from Binance
- indicators.py: Technical analysis and signal logic
- backtest.py: Backtesting and metrics calculation
- visualize.py: Visualization
- main.py: Integration and entrypoint

### Setup

1. Install dependencies:
   ```bash
   pip install python-binance pandas numpy ta matplotlib
   ```
2. Run main.py to execute the backtest and view results.

### Configuration

- Symbol: BTCUSDT
- Timeframe: 1h
- Candle timezone: UTC
- Start capital: $10,000
- Fees: 0.1% per trade
- Slippage: 0.01–0.05%

### Metrics

- Total/Win/Loss trades
- Win rate
- Max drawdown
- Profit factor
- Avg win/loss
- CAGR
- Longest losing streak

---

For questions or improvements, see the code comments and modular structure.

# My study:-

README.md - completed
visualize.py -
main.py -
indicators.py - completed
data.py - completed
backtest.py -
