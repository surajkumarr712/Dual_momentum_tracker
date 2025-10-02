import yfinance as yf, pandas as pd, os
from datetime import datetime, timedelta

TICKERS = {"HDFC":"HDFCBANK.NS", "ICICI":"ICICIBANK.NS", "BANKNIFTY":"^NSEBANK"}

def fetch(tkr, days=90):
    return yf.download(tkr, period=f"{days}d")["Adj Close"]

def momentum_score(prices, fast=20, slow=50):
    fast_ma = prices.rolling(fast).mean()
    slow_ma = prices.rolling(slow).mean()
    return (fast_ma > slow_ma).iloc[-1]   # True = bullish

def get_signals():
    prices = {name: fetch(tkr) for name, tkr in TICKERS.items()}
    hdfc_signal = momentum_score(prices["HDFC"])
    icici_signal = momentum_score(prices["ICICI"])
    banknifty = prices["BANKNIFTY"].iloc[-1]
    return {"HDFC":hdfc_signal, "ICICI":icici_signal, "BN_Close":round(banknifty,2)}