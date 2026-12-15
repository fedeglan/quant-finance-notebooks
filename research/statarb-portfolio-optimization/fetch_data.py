"""Rebuild data/statarb_prices.csv.gz from Yahoo Finance (split- and dividend-adjusted daily closes).

The committed file (data/statarb_prices.csv.gz) is the exact price panel used for the published
results, so this script does nothing when it exists. A fresh download covers the same tickers
but can differ slightly (Yahoo revises adjusted prices, and some tickers may fail to download).

    python fetch_data.py --force      # overwrite with a fresh Yahoo download
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "data", "statarb_prices.csv.gz")

if os.path.exists(OUT) and "--force" not in sys.argv:
    print("have", os.path.relpath(OUT)); sys.exit(0)

import yfinance as yf

# Ticker universe: read from the notebook (section 1) so that there is a single definition.
nb = json.load(open(os.path.join(HERE, "notebook.ipynb")))
code = next("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code" and "UNIVERSE = {" in "".join(c["source"]))
ns = {}; exec(code, ns)
tickers = ns["TICKERS"] + ns["FACTOR_ETFS"]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
d = yf.download(tickers, start="2010-06-01", end="2026-11-13", auto_adjust=True, progress=False)
px = d["Close"].dropna(axis=1, how="all")
px.index.name = "date"
px.to_csv(OUT, compression="gzip")
print(px.shape, px.index.min().date(), px.index.max().date())
