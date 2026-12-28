# MD-001 | Does the order of daily returns leave a signature?

Draft study for Ready Tensor • MarketDuck

## Primary question
Can a classifier identify the chronological sequence in a pair of original and randomly reordered PSEi return windows on unseen dates? Under exchangeability each ordering is equally plausible. The null paired accuracy is 50%. Shuffling keeps outliers and the empirical return distribution intact. A Gaussian control alone could reward a classifier just for spotting heavy tails.

## MD-002 | Source review
Candidate [Kaggle input inventory](https://www.kaggle.com/code/kerneler/starter-covid-19-world-major-indices-9e34868a-2/input) lists PSEi-Composite.csv, IDX-Composite.csv, SET.csv, Nikkei-225.csv and Dow-30.csv. Inventory only. No file or rights verified yet.

Record uploader, original provider, version, download date, checksum, citation, license and provider terms for analysis, figures and redistribution separately. If unclear, seek a documented alternative. Use only public sources. Keep downloads outside version control.

Require local trading date and positive finite closing index level. Record currency, index type, date range and revisions. Resolve duplicates against the provider. Check gaps against each exchange calendar. Never fill holidays. Exclude windows spanning unresolved gaps and report exclusions. Compare like index types over common calendar years.

## Planned experiment
1. Compute daily log returns ln(close_today / close_previous) on each local calendar. Partition periods chronologically into 60% training, 20% validation and 20% final test. Compute returns within partitions. Form disjoint 63-session return windows, dropping partial tails. Report counts. If fewer than 20 test windows per market, treat results as exploratory and seek longer histories.
2. Pair each window with a uniform shuffle within that window. Keep twins together. Exclude dates, market identifiers and price levels. Measure lag-one correlation of returns and absolute returns, plus longest same-sign run. Flag constant windows and document exclusions.
3. Compare a fixed absolute-return correlation rule with logistic regression standardized on training data. Select regularization on validation data alone. Freeze before opening test results. Score each pair by which twin has the higher original-class score. Award ties half credit.
4. Report paired accuracy by index, counts and uncertainty using moving-block bootstrap over consecutive test windows. Check sensitivity to block length. Repeat shuffles across seeds and average within each window before resampling. Repeats do not increase the independent sample count. Treat international comparisons as exploratory.
5. Run independent Gaussian and clustered controls first. Later compare with GARCH simulations fitted only on training periods. Publish seeds, versions, preprocessing decisions and failures.

## Interpretation
The pilot tests one statistic on whole synthetic series. It does not implement the classifier. Rejection can reflect changing volatility or structural breaks. It cannot establish next-day predictability, profitability or market inefficiency. A weak result may reflect limited data or insensitive features.
