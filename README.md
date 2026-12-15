# Quant finance notebooks

Federico M. Glancszpigel — quantitative researcher, Buenos Aires

[LinkedIn](https://linkedin.com/in/federico-glancszpigel) · [Medium](https://fglancszpigel.medium.com)

Research notebooks on market anomalies, factor models, regime detection and portfolio construction. Each study runs end to end from public data and reports its negative results as well as its positive ones.

## Research

| Study | Question | Headline finding | Notebook | Article |
|---|---|---|---|---|
| Alpha decay | How much of 13 classic signals survives publication? | Mean Sharpe falls from 0.58 in-sample to 0.16 post-publication and 0.07 over the last ten years. | [research/alpha-decay](research/alpha-decay) | [Medium](https://fglancszpigel.medium.com/alpha-decay-where-are-the-textbook-signals-today-0350e7b21f94) |
| Carry with regime shift | Do regime detectors improve emerging-market carry? | Always-on carry beats every regime-gated variant out of sample (2015-2025); bootstrap probabilities 0.33, 0.45, 0.13. | [research/carry-regime-shift](research/carry-regime-shift) | [Medium](https://fglancszpigel.medium.com/anticipating-currency-meltdowns-in-emerging-markets-eab408abc767) |
| Causal factor investing | Does a causal graph improve factor selection? | No: net Sharpe difference at 20 bps is -0.13 [-0.34, +0.11] (min-variance) and -0.02 [-0.26, +0.20] (inverse volatility). | [research/causal-factor-investing](research/causal-factor-investing) | [Medium](https://fglancszpigel.medium.com/is-causal-factor-investing-worth-it-442a302a43d3) |
| Kalshi vs. VIX | Who prices the S&P 500 better? | Kalshi mid Brier 0.1133 beats the best raw VIX1D benchmark (0.1209); one scaling constant closes most of the gap. | [research/kalshi-vs-vix](research/kalshi-vs-vix) | [Medium](https://fglancszpigel.medium.com/prediction-markets-vs-traditional-markets-who-prices-the-s-p-500-better-4813df71de85) |
| Statistical arbitrage portfolio optimization | Does any of 19 weighting methods beat 1/N? | No: 1/N has the best gross Sharpe (0.84) on the PCA-residual book; pairs book is near zero or negative. | [research/statarb-portfolio-optimization](research/statarb-portfolio-optimization) | [Medium](https://fglancszpigel.medium.com/portfolio-optimization-in-statistical-arbitrage-a-deep-dive-34ae4b70e19f) |
| Chaos in markets | Is there nonlinear determinism in returns? | 6.8% of rolling return windows flagged against 5% by chance; non-overlapping 6.3% (p = 0.249). | [research/chaos-in-markets](research/chaos-in-markets) | [Medium](https://fglancszpigel.medium.com/chaos-is-there-evidence-of-chaotic-behavior-in-financial-markets-79d6ba9b510a) |
| Seasonal anomalies | Are calendar effects still there? | No post-publication test survives Holm at 5%; January small-minus-big falls from 2.98% to 0.47% a month. | [research/seasonal-anomalies](research/seasonal-anomalies) | [Medium](https://fglancszpigel.medium.com/the-january-effect-and-other-seasonal-market-anomalies-where-are-they-today-2ecf6b84ecb1) |

## Derivatives and risk

- [Pricing rainbow options](derivatives-and-risk/pricing-rainbow-options.ipynb)
- [Least-squares Monte Carlo for American options](derivatives-and-risk/lsmc-american-options.ipynb)
- [Value-at-risk estimation on the S&P 500](derivatives-and-risk/var-estimation-sp500.ipynb)
- [DebtRank systemic risk](derivatives-and-risk/debtrank-systemic-risk.ipynb)
- [Credit risk models](derivatives-and-risk/credit-risk-models.ipynb)

Earlier coursework is kept in [archive](archive).

## How to reproduce

```
make env                          # .venv with the pinned requirements (uv, Python 3.11)
make run                          # executes the seven research notebooks in place
make run STUDY=alpha-decay        # a single study
make run STUDY=derivatives        # the five notebooks in derivatives-and-risk (about an hour; rainbow options 35 min, credit risk 14 min)
```

`run_all.sh` runs each study's `fetch_data.py` when it has one, then executes `notebook.ipynb`. Each study README has a Data section stating the source and what is committed. Run times: five studies take under 11 minutes; statarb-portfolio-optimization takes about an hour and chaos-in-markets several hours on a full recompute (`N_JOBS` sets the cores).
