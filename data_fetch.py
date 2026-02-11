import yfinance as yf
import pandas as pd
def fetch_stock_data(symbol:str):
    df = yf.download(symbol,period="1y")
    if df.empty:
        raise ValueError("no data returned from yahoo finance")
    df.reset_index(inplace=True)
    return df