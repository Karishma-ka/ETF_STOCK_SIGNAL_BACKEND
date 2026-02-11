import yfinance as yf
import pandas as pd


def fetch_stock_data(symbol: str) -> pd.DataFrame:
    try:
        df = yf.download(symbol, period="1y", progress=False)
    except Exception as e:
        raise ValueError("Failed to fetch data from Yahoo Finance")

    if df is None or df.empty:
        raise ValueError(f"No data returned for symbol: {symbol}")

    df = df.reset_index()
    return df
