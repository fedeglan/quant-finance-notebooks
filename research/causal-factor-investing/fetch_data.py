"""Download the public inputs of the causal factor investing study into data/ (about 2.5 MB).

Sources
  - JKP factors (US, capped value-weighted) and factor metadata: github.com/bkelly-lab/jkp-data
  - Fama-French factors (ff6) and Open Source Asset Pricing factors (osap), as processed in the
    author's repository github.com/fedeglan/PAPER-The-Stationarity-Assumption-Is-Free

Files already present are skipped; use --force to download again.
"""
import os, sys, urllib.request

BASE_JKP = "https://raw.githubusercontent.com/bkelly-lab/jkp-data/main"
BASE_PAPER = "https://raw.githubusercontent.com/fedeglan/PAPER-The-Stationarity-Assumption-Is-Free/main/data/processed"
URLS = {
    "jkp.parquet": f"{BASE_JKP}/documentation/sas_to_python/data/US_factors_SAS.parquet",
    "jkp_py.parquet": f"{BASE_JKP}/documentation/sas_to_python/data/US_factors_py.parquet",
    "factor_details.xlsx": f"{BASE_JKP}/src/jkp/data/resources/factor_details.xlsx",
    "ff6.parquet": f"{BASE_PAPER}/ff6_factors.parquet",
    "osap.parquet": f"{BASE_PAPER}/osap_factors.parquet",
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "data")
    os.makedirs(out, exist_ok=True)
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if os.path.exists(path) and "--force" not in sys.argv:
            print("have", name); continue
        print("downloading", name); urllib.request.urlretrieve(url, path)
