"""Rebuild data/seasonal_anomalies_dataset.parquet (long format: date, frequency, series, value).

The committed file is the exact panel used for the published results, so this script does nothing
when it exists. A fresh download extends the sample to today and Yahoo revises old history from time
to time, so numbers will differ slightly from the published ones.

Sources
  daily   : closes of eight price indices (no dividends), Yahoo Finance chart endpoint
  monthly : Fama-French Mkt-RF, SMB and RF (percent), Kenneth R. French Data Library
            (F-F_Research_Data_Factors, monthly, 1926-07 onward)

    python fetch_data.py --force
"""
import io, json, os, sys, time, urllib.parse, urllib.request, zipfile
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "seasonal_anomalies_dataset.parquet")
INDICES = {"GSPC": "^GSPC", "IXIC": "^IXIC", "RUT": "^RUT", "FTSE": "^FTSE", "GDAXI": "^GDAXI",
           "N225": "^N225", "HSI": "^HSI", "BVSP": "^BVSP"}
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"


def yahoo_close(ticker):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(ticker)}"
           "?period1=0&period2=1795000000&interval=1d&events=history")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(3):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]
            s = pd.Series(r["indicators"]["quote"][0]["close"], index=pd.to_datetime(r["timestamp"], unit="s").normalize(), dtype="float64").dropna()
            return s[~s.index.duplicated(keep="last")]
        except Exception as e:
            print(ticker, "retry", attempt, str(e)[:80]); time.sleep(3)
    raise RuntimeError(f"could not download {ticker}")


def french_monthly():
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(FRENCH, timeout=60).read()))
    lines = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    rows = []
    for ln in lines:
        p = [x.strip() for x in ln.split(",")]
        if len(p) >= 5 and len(p[0]) == 6 and p[0].isdigit():      # monthly block only (annual block has 4-digit dates)
            rows.append((pd.Timestamp(int(p[0][:4]), int(p[0][4:]), 1), *map(float, p[1:5])))
    d = pd.DataFrame(rows, columns=["date", "mkt_rf", "smb", "hml", "rf"]).set_index("date")
    return d[["mkt_rf", "smb", "rf"]]


if __name__ == "__main__":
    if os.path.exists(OUT) and "--force" not in sys.argv:
        print("have", os.path.relpath(OUT)); sys.exit(0)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    parts = []
    for name, tk in INDICES.items():
        s = yahoo_close(tk); print(name, len(s)); time.sleep(1)
        parts.append(pd.DataFrame({"date": s.index, "frequency": "daily", "series": name, "value": s.values}))
    ff = french_monthly()
    for c in ff.columns:
        parts.append(pd.DataFrame({"date": ff.index, "frequency": "monthly", "series": c, "value": ff[c].values}))
    out = pd.concat(parts, ignore_index=True).astype({"frequency": "category", "series": "category"})
    out.to_parquet(OUT, index=False)
    print(out.shape)
