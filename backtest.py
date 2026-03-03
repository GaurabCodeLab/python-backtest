import pandas as pd
import numpy as np
import time

class Backtester:
    def __init__(self, df: pd.DataFrame, start_capital: float = 10000.0, fee: float = 0.001, slippage: float = 0.0005):
        self.df = df.copy()
        self.start_capital = start_capital
        self.fee = fee
        self.slippage = slippage
        self.trades = []
        self.equity_curve = []

    def run(self):
        capital = self.start_capital
        position = 0
        entry_price = 0
        for i in range(len(self.df) - 1):
            row = self.df.iloc[i]
            next_row = self.df.iloc[i + 1]
            # Buy signal
            if row['buy_signal'] and position == 0:
                entry_price = next_row['open'] * (1 + self.slippage)
                qty = (capital / entry_price) * (1 - self.fee)  # Fee deducted from crypto received
                capital = 0  # All capital converted to crypto
                position = qty
                self.trades.append({'type': 'buy', 'entry_time': next_row['open_time'], 'entry_price': entry_price, 'qty': qty})
            # Sell signal
            elif row['sell_signal'] and position > 0:
                exit_price = next_row['open'] * (1 - self.slippage)
                capital = position * exit_price
                capital -= capital * self.fee
                pnl = (exit_price - entry_price) / entry_price
                self.trades[-1].update({'exit_time': next_row['open_time'], 'exit_price': exit_price, 'pnl': pnl})
                position = 0
                entry_price = 0
            self.equity_curve.append(capital if position == 0 else position * row['close'])
        # Close open position at last candle
        if position > 0:
            last_row = self.df.iloc[-1]
            exit_price = last_row['close'] * (1 - self.slippage)
            capital = position * exit_price
            capital -= capital * self.fee
            pnl = (exit_price - entry_price) / entry_price
            self.trades[-1].update({'exit_time': last_row['open_time'], 'exit_price': exit_price, 'pnl': pnl})
            position = 0
        self.final_capital = capital
        return self.trades, self.equity_curve

    def calculate_metrics(self):
        trades = []
        for t in self.trades:
            if 'exit_price' in t:
                trades.append(t)
        total = len(trades)
        wins = 0
        for t in trades:
            if t['pnl'] > 0:
                wins += 1
        losses = total - wins
        win_rate = wins / total if total > 0 else 0
        gross_profit = 0
        for t in trades:
            if t['pnl'] > 0:
                gross_profit += t['pnl']
        gross_loss = 0
        for t in trades:
            if t['pnl'] < 0:
                gross_loss -= t['pnl']
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else np.inf
        win_pnls = []
        for t in trades:
            if t['pnl'] > 0:
                win_pnls.append(t['pnl'])
        avg_win = np.mean(win_pnls) if wins > 0 else 0
        loss_pnls = []
        for t in trades:
            if t['pnl'] < 0:
                loss_pnls.append(t['pnl'])
        avg_loss = np.mean(loss_pnls) if losses > 0 else 0
        days = (self.df['open_time'].iloc[-1] - self.df['open_time'].iloc[0]).days
        cagr = ((self.final_capital / self.start_capital) ** (365 / days) - 1) * 100 if days > 0 else 0
        # Max drawdown
        equity = np.array(self.equity_curve)
        peak = np.maximum.accumulate(equity)
        drawdown = (equity - peak) / peak
        max_drawdown = drawdown.min() * 100
        # Longest losing streak
        streak = 0
        max_streak = 0
        for t in trades:
            if t['pnl'] < 0:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0
        return {
            'total_trades': total,
            'win_trades': wins,
            'loss_trades': losses,
            'win_rate': win_rate,
            'max_drawdown': max_drawdown,
            'profit_factor': profit_factor,
            'avg_win': avg_win,
            'avg_loss': avg_loss,
            'cagr': cagr,
            'longest_losing_streak': max_streak,
            'final_capital': self.final_capital
        }
