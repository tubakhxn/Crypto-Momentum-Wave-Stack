"""
Loads crypto price data using yfinance, with mock fallback.
"""
import pandas as pd
import numpy as np
try:
    import yfinance as yf
except ImportError:
    yf = None

def load_crypto_data(symbol: str = 'BTC-USD', period: str = '90d', interval: str = '1h') -> pd.DataFrame:
    """
    Loads crypto price data. Falls back to mock data if yfinance fails.
    """
    if yf is not None:
        try:
            df = yf.download(symbol, period=period, interval=interval, progress=False)
            if not df.empty:
                df = df[['Close']].rename(columns={'Close': 'price'})
                df.reset_index(inplace=True)
                return df
        except Exception:
            pass
    # Mock data fallback
    dates = pd.date_range(end=pd.Timestamp.now(), periods=500, freq='h')
    price = np.cumsum(np.random.randn(500)) + 30000
    df = pd.DataFrame({'Datetime': dates, 'price': price})
    return df
