# Carry trade with regime shift in emerging markets

**Article.** [Anticipating currency meltdowns in emerging markets](https://fglancszpigel.medium.com/anticipating-currency-meltdowns-in-emerging-markets-eab408abc767)

**Question.** Does a regime detector (Gaussian mixture, hidden Markov model, volatility management) improve a carry portfolio in seven emerging-market currencies (TRY, ZAR, MXN, INR, ARS, COP, CLP)?
**Data.** `data/fx_rates.parquet` (monthly local currency per USD, many countries, from 1966) and `data/interest_rates.parquet` (daily policy rates). Both are committed (1.2 MB). Their original source is not documented in the notebook or the repository, so there is no fetch script; it needs to be named here by the author.
**Method.** Monthly carry excess return per currency, 2002-2025. Regime features are the 3-month volatility and cross-sectional dispersion of the portfolio return. Detectors are fitted before 2015 and traded strictly out of sample over 2015-2025 with transaction costs; a block bootstrap tests whether the ranking is noise; a per-currency breakdown explains it.
**Headline.** Always-on carry beats every regime-gated variant on point estimate over 2015-2025; the bootstrap probabilities that the GMM, HMM and volatility-managed variants beat always-on are 0.33, 0.45 and 0.13. The regime split works for Argentina and not for Turkey, whose losses are negative in both regimes.
**Run.** `python -m nbconvert --to notebook --execute --inplace notebook.ipynb` (about 15 seconds). Figures are written to `figures/`.
