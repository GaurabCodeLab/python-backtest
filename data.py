import pandas as pd
from binance.client import Client
from datetime import datetime, timedelta
import time

class BinanceDataFetcher:
    def __init__(self, api_key: str, api_secret: str):
        self.client = Client(api_key, api_secret)

    def fetch_ohlc(self, symbol: str, interval: str, start_time: str, end_time: str) -> pd.DataFrame:
        """
        Fetch historical OHLCV data from Binance.
        Returns a pandas DataFrame with UTC timestamps.
        """
        klines = []
        limit = 1000
        start_dt = pd.to_datetime(start_time)
        end_dt = pd.to_datetime(end_time)
        while start_dt < end_dt:
            batch_end = start_dt + timedelta(hours=limit)
            batch_end = min(batch_end, end_dt)
            batch_klines = self.client.get_historical_klines(
                symbol,
                interval,
                start_dt.strftime('%Y-%m-%d %H:%M:%S'),
                batch_end.strftime('%Y-%m-%d %H:%M:%S'),
                limit=limit
            )
            klines.extend(batch_klines)
            if batch_end>=end_dt:
                break
            start_dt = batch_end
            time.sleep(0.5)  # avoid rate 
        df = pd.DataFrame(klines, columns=[
            'open_time', 'open', 'high', 'low', 'close', 'volume',
            'close_time', 'quote_asset_volume', 'number_of_trades',
            'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
        ])
        df['open_time'] = pd.to_datetime(df['open_time'], unit='ms', utc=True)
        df['close_time'] = pd.to_datetime(df['close_time'], unit='ms', utc=True)
        df = df[['open_time', 'open', 'high', 'low', 'close', 'volume', 'close_time']]
        df = df.astype({'open': 'float', 'high': 'float', 'low': 'float', 'close': 'float', 'volume': 'float'})
        return df
