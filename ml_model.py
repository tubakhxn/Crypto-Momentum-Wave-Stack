"""
ML smoothing and prediction for momentum signals.
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def smooth_signals(df: pd.DataFrame, windows: list) -> pd.DataFrame:
    """
    Smooths each momentum signal using rolling mean and regression.
    Adds columns: 'smoothed_{window}'
    """
    out = df.copy()
    for w in windows:
        # Rolling mean
        out[f'smoothed_{w}'] = out[f'momentum_{w}'].rolling(window=3, min_periods=1).mean()
        # Optional: regression smoothing (fit to last N points)
        # (For demo, just use rolling mean)
    return out

def predict_next_momentum(df: pd.DataFrame, windows: list) -> dict:
    """
    Predicts next-step momentum for each window using linear regression.
    Returns a dict: {window: predicted_value}
    """
    preds = {}
    for w in windows:
        col = f'smoothed_{w}'
        y = df[col].dropna().values
        if len(y) > 5:
            X = np.arange(len(y)).reshape(-1, 1)
            model = LinearRegression().fit(X, y)
            preds[w] = model.predict([[len(y)]])[0]
        else:
            preds[w] = np.nan
    return preds
