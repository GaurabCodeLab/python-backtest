import matplotlib.pyplot as plt
import pandas as pd

def plot_equity_curve(equity_curve: list, df: pd.DataFrame):
    plt.figure(figsize=(12, 6))
    plt.plot(df['open_time'], equity_curve, label='Equity Curve')
    plt.title('Equity Curve')
    plt.xlabel('Date')
    plt.ylabel('Equity ($)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plot_signals(df: pd.DataFrame):
    plt.figure(figsize=(12, 6))
    plt.plot(df['open_time'], df['close'], label='Close Price')
    plt.plot(df['open_time'], df['ema9'], label='EMA 9')
    plt.plot(df['open_time'], df['ema20'], label='EMA 20')
    plt.plot(df['open_time'], df['ema200'], label='EMA 200')
    buy_signals = df[df['buy_signal']]
    sell_signals = df[df['sell_signal']]
    plt.scatter(buy_signals['open_time'], buy_signals['close'], marker='^', color='g', label='Buy Signal', alpha=0.7)
    plt.scatter(sell_signals['open_time'], sell_signals['close'], marker='v', color='r', label='Sell Signal', alpha=0.7)
    plt.title('Buy/Sell Signals on BTCUSDT')
    plt.xlabel('Date')
    plt.ylabel('Price ($)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
