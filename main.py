"""
Crypto Momentum Wave Stack - Main Entry Point
"""
from data_loader import load_crypto_data
from indicators import compute_momentum_indicators
from ml_model import smooth_signals, predict_next_momentum
from visualization import animate_momentum_waves


def main():
    # Load data (BTC-USD by default, fallback to mock data)
    df = load_crypto_data('BTC-USD')

    # Compute momentum indicators for different windows
    windows = [5, 20, 50]
    momentum_df = compute_momentum_indicators(df, windows)

    # Smooth signals using ML/regression
    smoothed_df = smooth_signals(momentum_df, windows)

    # Optionally predict next-step momentum (demo)
    predictions = predict_next_momentum(smoothed_df, windows)

    # Animate visualization
    animate_momentum_waves(df, smoothed_df, windows, predictions)


if __name__ == "__main__":
    main()
