# Chaos in markets: is there low-dimensional structure in returns?

**Article.** [Chaos: is there evidence of chaotic behavior in financial markets?](https://fglancszpigel.medium.com/chaos-is-there-evidence-of-chaotic-behavior-in-financial-markets-79d6ba9b510a)

**Question.** Do nonlinear determinism tests (simplex projection, BDS, detrended fluctuation analysis) find structure in 17 daily market series beyond what linear and GARCH nulls produce?
**Data.** `data/prices.parquet`: daily dividend-adjusted closes from Yahoo Finance for 17 assets (equity indices, VIX, gold, oil, copper, bitcoin, EURUSD, the 10-year yield, TLT, EEM). `python fetch_data.py --force` rebuilds it; a fresh download extends to today and Yahoo revises history, so rerun numbers differ slightly from the committed ones.
**Method.** Rolling 750-day windows tested against IAAFT surrogates, a GARCH(1,1)-t null and a linear null, with calibration of false-positive rates on simulated data, non-overlapping window counts and binomial tests. Calibration results are cached in `results/`.
**Headline.** 75 of 1,107 rolling return windows are flagged (6.8%; the first published run gave 76, since surrogate draws differ between runs) against 5% expected by chance; the 12 of 191 non-overlapping windows flagged (6.3%) are consistent with chance (binomial p = 0.249). Volatility is flagged in 4.3% of windows against a GARCH(1,1)-t null and 24.2% against a linear null, so the volatility signal is explained by conditional heteroskedasticity.
**Run.** The first full run computes everything and takes several hours; set `N_JOBS` to the number of cores (`N_JOBS=4 ./run_all.sh chaos-in-markets`).
