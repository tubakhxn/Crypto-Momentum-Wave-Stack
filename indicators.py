"""
Momentum indicator calculations for multiple timeframes.
"""
import pandas as pd
import numpy as np

def compute_momentum_indicators(df: pd.DataFrame, windows: list) -> pd.DataFrame:
    """
    Computes momentum (rate of change) for each window.
    Returns a DataFrame with columns: ['Datetime', 'price', 'momentum_{window}', ...]
    """
    out = df[['Datetime', 'price']].copy()
    for w in windows:
        out[f'momentum_{w}'] = df['price'].diff(w)
    return out
