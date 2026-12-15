"""Rebuild data/prices.parquet (long format: date, asset, close) from the Yahoo Finance chart endpoint.

The committed file is the exact panel used for the published results, so this script does nothing
when it exists. A fresh download reaches today's date and Yahoo revises old history from time to
time, so numbers will differ slightly from the published ones.

    python fetch_data.py --force
"""
import json, os, sys, time, urllib.parse, urllib.request
import pandas as pd

TICKERS = ["^GSPC", "^IXIC", "^RUT", "^N225", "^GDAXI", "^FTSE", "^BVSP", "^HSI", "^VIX", "GC=F", "CL=F", "HG=F",
           "BTC-USD", "EURUSD=X", "^TNX", "TLT", "EEM"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "prices.parquet")


def fetch_yahoo(ticker):
    """Full daily history of one ticker (dividend-adjusted close where Yahoo provides it)."""
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(ticker)}"
           "?period1=0&period2=1795000000&interval=1d&events=history")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(3):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]
            idx = pd.to_datetime(r["timestamp"], unit="s").normalize()
            adj = r["indicators"].get("adjclose", [{}])[0].get("adjclose", r["indicators"]["quote"][0]["close"])
            s = pd.Series(adj, index=idx, dtype="float64").dropna()
            s = s[~s.index.duplicated(keep="last")]
            return pd.DataFrame({"date": s.index, "asset": ticker.replace("^", "").replace("=", "_"), "close": s.values})
        except Exception as e:
            print(ticker, "retry", attempt, str(e)[:80]); time.sleep(3)
    return None


if __name__ == "__main__":
    if os.path.exists(OUT) and "--force" not in sys.argv:
        print("have", os.path.relpath(OUT)); sys.exit(0)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    frames = []
    for t in TICKERS:
        f = fetch_yahoo(t); print(t, 0 if f is None else len(f)); time.sleep(1)
        if f is not None:
            frames.append(f)
    pd.concat(frames, ignore_index=True).astype({"asset": "category"}).to_parquet(OUT, index=False, compression="zstd")
