# Is causal factor investing worth it?

**Article.** [Is causal factor investing worth it?](https://fglancszpigel.medium.com/is-causal-factor-investing-worth-it-442a302a43d3)

**Question.** Does screening factors with a causal graph (PC algorithm, Lopez de Prado and Zoonekynd protocol) beat a plain t-statistic screen once publication dates and trading costs are respected?
**Data.** 142 US value-weighted factors from the JKP factor library (`bkelly-lab/jkp-data` on GitHub) with factor metadata, plus the market excess return and the first-universe OSAP factors from `fedeglan/PAPER-The-Stationarity-Assumption-Is-Free`. `python fetch_data.py` downloads them into `data/` (about 7 MB, not committed; the notebook also downloads them when missing).
**Method.** Associational and causal factor models compared over July 2000 to December 2024 at 0, 10 and 20 bps a month of cost, with block-bootstrap intervals, deflated Sharpe ratio and probability of backtest overfitting; pre-registered placebos (random factor sets, random graphs, shuffled arrows); a simulated control market with a known graph; validation checks and an audit of every number in the Medium article of the same name.
**Headline.** The causal model does not beat the simple one: the difference in net Sharpe ratio at 20 bps is -0.13 [-0.34, +0.11] for the minimum-variance weighting and -0.02 [-0.26, +0.20] for inverse volatility, and the causal variant wins 10 of 16 and 12 of 16 matched configurations. PBO is 0.63 and 0.29.
**Run.** `FAST = False` takes about 10 minutes on this setup (about 20 on one core); `FAST = True` takes about 3. Intermediate results are cached in `cache/` (not committed). All 53 audited numbers match the article.
