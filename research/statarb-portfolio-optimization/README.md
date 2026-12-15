# Statistical arbitrage: does portfolio construction beat 1/N?

**Article.** [Portfolio optimization in statistical arbitrage: a deep dive](https://fglancszpigel.medium.com/portfolio-optimization-in-statistical-arbitrage-a-deep-dive-34ae4b70e19f)

**Question.** Across 19 weighting methods (mean-variance, shrinkage, risk parity, min-CVaR, hierarchical, meta-labeling and others), does any beat equal weighting on a PCA-residual book and a pairs book of US stocks?
**Data.** `data/statarb_prices.csv.gz`: daily adjusted prices for 216 US tickers, 4,140 days from 2010-06 (Yahoo Finance via yfinance), committed (6.4 MB). `python fetch_data.py` downloads a fresh panel if the file is absent; a fresh download reaches today's date, so results will differ.
**Method.** Walk-forward residual and pair signals, each weighting method scaled to a 10% volatility target, gross and net of costs, block-bootstrap intervals on Sharpe ratios and cost sensitivity to 2 bps and above.
**Headline.** On the PCA-residual book 1/N is the best method (gross Sharpe 0.84, interval [0.28, 1.41]) and no method beats it; minimum-variance with nonlinear shrinkage reaches 0.34 and min-CVaR 0.38. On the pairs book everything is near zero or negative (1/N -0.29) and only meta-labeling is positive (0.38, interval includes zero). At 2 bps the 1/N net Sharpe falls to 0.07.
**Run.** About one hour on two cores. Intermediate results are cached in `out/` (not committed). The original workbook (`statarb_dataset.xlsx`, 15.6 MB) held result sheets as well as prices; it was removed for size and remains in git history.
