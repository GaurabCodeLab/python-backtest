import os
import pandas as pd
from data import BinanceDataFetcher
from indicators import SignalGenerator
from backtest import Backtester
from visualize import plot_equity_curve, plot_signals

# Set your Binance API keys here
BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', 'I5PssdYReQuwf25XJMvZfldy3pT7VlVpYfWi0nqx94SPRPpAWf7Ff9rsKpKoTAOm')
BINANCE_API_SECRET = os.getenv('BINANCE_API_SECRET', 'ch0NPQrsaWPyMZ5gzG1QPRMG6Gz0AT9cgviBd4qu0jhLENowAo8BEOfChZYesMfu')


SYMBOL = 'SOLUSDT'
INTERVAL = '1h'
START_CAPITAL = 10000.0
FEE = 0.001  # 0.1%
SLIPPAGE = 0.0005  # 0.05%


# Calculate start and end dates for 3 years using timezone-aware UTC datetimes
import datetime
end_time = datetime.datetime.now(datetime.timezone.utc)
start_time = end_time - datetime.timedelta(days=3*365)


fetcher = BinanceDataFetcher(BINANCE_API_KEY, BINANCE_API_SECRET)

# print("start time 1", start_time, type(start_time))
# print("end time 1", end_time, type(end_time))
# print("start time 2", pd.to_datetime(start_time), type(pd.to_datetime(start_time)))
# print("end time 2", pd.to_datetime(end_time), type(pd.to_datetime(end_time)))
# print("start time 3", start_time.strftime('%Y-%m-%d %H:%M:%S'), type(start_time.strftime('%Y-%m-%d %H:%M:%S')))
# print("end time 3", end_time.strftime('%Y-%m-%d %H:%M:%S'), type(end_time.strftime('%Y-%m-%d %H:%M:%S')))



df = fetcher.fetch_ohlc(
    symbol=SYMBOL,
    interval=INTERVAL,
    start_time=start_time,
    end_time=end_time
)



signal_gen = SignalGenerator(df)
signal_df = signal_gen.generate_signals()

# Merge signals back to original df for plotting
for col in ['ema9', 'ema20', 'ema200', 'buy_signal', 'sell_signal']:
    df[col] = signal_df[col] if col in signal_df else None

backtester = Backtester(df, start_capital=START_CAPITAL, fee=FEE, slippage=SLIPPAGE)
trades, equity_curve = backtester.run()
metrics = backtester.calculate_metrics()

# print("Backtest Metrics:")
# for k, v in metrics.items():
#     print(f"{k}: {v}")

# plot_equity_curve(equity_curve, df)
# plot_signals(df)
