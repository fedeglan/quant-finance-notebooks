# Kalshi vs. the VIX: who prices the S&P 500 better?

**Article.** [Prediction markets vs. traditional markets: who prices the S&P 500 better?](https://fglancszpigel.medium.com/prediction-markets-vs-traditional-markets-who-prices-the-s-p-500-better-4813df71de85)

**Question.** Do Kalshi's daily S&P 500 prediction-market probabilities beat probabilities implied by the VIX family of volatility indices, and can the gap be traded?
**Data.** `data/kalshi_spx_vix_quotes.csv`: 1,735 Kalshi daily-ladder quotes on 616 days (June 2023 to October 2026), read at 09:31 ET from 1-minute candles, joined with contract results, S&P 500 open and close (Yahoo Finance) and Cboe volatility indices (VIX, VIX9D, VIX1D, VIX3M, VIX6M, VIX1Y, SKEW). The file is the post-filter sample. The script that collected and filtered the quotes is not in this repository, so the CSV is committed (0.4 MB) and there is no fetch script.
**Method.** A zero-drift lognormal probability N(d2) from each volatility index, compared with the Kalshi mid by Brier score with a day-block bootstrap; one scaling constant fitted before 2025 and tested after; regimes by VIX level, term structure and SKEW; favorite/longshot and walk-forward trading backtests with fees.
**Headline.** The Kalshi mid (Brier 0.1133) beats every raw volatility-index benchmark; the closest, VIX1D, scores 0.1209. One scaling constant on VIX1D (0.68) closes most of the gap (difference 0.0021, interval includes zero), and the trading backtests have intervals that include zero.
**Run.** `python -m nbconvert --to notebook --execute --inplace notebook.ipynb` (about 15 seconds). Figures are written to `figures/`.
