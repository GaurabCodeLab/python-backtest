import pandas as pd
import ta

class SignalGenerator:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self._calculate_emas()

    def _calculate_emas(self):
        self.df['ema9'] = ta.trend.ema_indicator(self.df['close'], window=9)
        self.df['ema20'] = ta.trend.ema_indicator(self.df['close'], window=20)
        self.df['ema200'] = ta.trend.ema_indicator(self.df['close'], window=200)

    def generate_signals(self):
        self.df['buy_signal'] = (
            (self.df['ema9'] > self.df['ema20']) &
            (self.df['ema9'].shift(1) <= self.df['ema20'].shift(1)) &
            (self.df['close'] > self.df['ema200'])
        )
        self.df['sell_signal'] = (
            (self.df['ema9'] < self.df['ema20']) &
            (self.df['ema9'].shift(1) >= self.df['ema20'].shift(1))
        )
        return self.df[['open_time', 'close',"ema9", "ema20", "ema200", 'buy_signal', 'sell_signal', "volume"]]
