# The January effect and other seasonal anomalies: where are they today?

**Article.** [The January effect and other seasonal market anomalies: where are they today?](https://fglancszpigel.medium.com/the-january-effect-and-other-seasonal-market-anomalies-where-are-they-today-2ecf6b84ecb1)

**Question.** Nine calendar anomalies (January, Halloween, turn of the month, Monday, pre-holiday, Santa Claus, option expiration, FOMC days, small-cap January): is anything left after publication?
**Data.** `data/seasonal_anomalies_dataset.parquet` (long format, 0.8 MB). Daily closes of the S&P 500, Nasdaq, Russell 2000, FTSE 100, DAX, Nikkei 225, Hang Seng and Bovespa (price indices, Yahoo Finance) and monthly Fama-French Mkt-RF, SMB and RF (Kenneth R. French Data Library). `python fetch_data.py --force` rebuilds the file from those sources; the French file is re-vised slightly over time and Yahoo history extends to the download date, so a rebuild reproduces the results only approximately.
**Method.** Calendar flags, HAC (Newey-West) t-statistics before and after each paper's publication, Holm correction across the nine tests, rolling 10-year t-statistics, placebo windows, trading rules with costs, and a check across eight indices.
**Headline.** No post-publication test survives the Holm correction at 5%, and no last-10-year |t| exceeds 1.96. The small-minus-big January premium falls from 2.98% a month (t 6.88) before 1984 to 0.47% (t 0.95) after.
**Run.** `python -m nbconvert --to notebook --execute --inplace notebook.ipynb` (under a minute). Figures and tables are written to `figures/` and `tables/`.
