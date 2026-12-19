# r2_fc35_inventory_surprise_10q__z_h60

__h60 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 15% / 65% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.70 |
| residual Sharpe after momentum and reversal | 0.45 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.71 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 2.47 | 2.56 |
| P&L t-stat, gross, unsmoothed | 1.69 | 2.22 |
| Sharpe, gross, best-net half-life | 0.25 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.02 |
| best-net half-life | 10 | 5 |
| style R² | 0.08 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.45** | 0.08 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.53 | 0.45 | 0.08 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.02 | -0.03 | 0.01 | -0.06 | 0.18 | -0.03 | -0.02 | 0.11 | -0.08 | -0.08 | -0.04 | -0.02 | 0.15 | 0.08 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.53 | -0.49% | 1.25% | 9.9% |
| 2 | -0.19 | 0.39 | -0.36% | 0.83% | 6.6% |
| 5 | -0.16 | 0.31 | -0.30% | 0.63% | 5.0% |
| 10 | -0.15 | 0.25 | -0.28% | 0.49% | 3.9% |
| 20 | -0.15 | 0.19 | -0.28% | 0.39% | 3.1% |
| 40 | -0.20 | 0.11 | -0.37% | 0.34% | 2.7% |
| 60 | -0.23 | 0.07 | -0.44% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.11 | 0.12 | 0.09 | 0.09 | 0.09 | 0.09 | 0.06 | 0.04 | 0.03 | 0.04 | 0.05 | 0.06 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.10 | -0.57 | 0.10 | -0.57 | -0.27 | -0.61 |
| 2013 | -0.01 | 0.12 | -0.90 | 0.12 | -0.90 | 0.41 | -0.08 |
| 2014 | 0.32 | 2.47 | 1.70 | 2.47 | 1.70 | 1.59 | 1.18 |
| 2015 | 0.29 | 1.90 | 0.95 | 1.90 | 0.95 | 1.00 | 0.53 |
| 2016 | 0.28 | 1.37 | 0.46 | 1.37 | 0.46 | 1.50 | 1.02 |
| 2017 | 0.06 | 0.02 | -0.91 | 0.02 | -0.91 | -1.23 | -1.75 |
| 2018 | 0.11 | 1.26 | 0.41 | 1.26 | 0.41 | 0.75 | 0.33 |
| 2019 | -0.21 | -0.20 | -0.94 | -0.20 | -0.94 | -0.20 | -0.58 |
| 2020 | -0.04 | -1.36 | -1.98 | -1.36 | -1.98 | -1.12 | -1.43 |
| 2021 | 0.39 | 0.76 | 0.03 | 0.76 | 0.03 | 0.85 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -33% of the gross P&L (15% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.01% against 1.00%).
- Against the market: long side 0.91% a year (Sharpe 0.42), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 8.18%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.00% | 0.85 | 0.30 |
| mid | 14% | 0.14% | 0.12 | 0.29 |
| high | -13% | -0.13% | -0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.159% | 15.8% | 60 |
| SPWRA@2008-09-30 | SPWR | 0.150% | 14.9% | 1937 |
| PLCE@2004-01-02 | PLCE | -0.143% | -14.3% | 2049 |
| HPQ@2004-01-02 | HPQ | 0.128% | 12.7% | 2285 |
| FSLR@2006-11-17 | FSLR | 0.118% | 11.7% | 1783 |
| KSS@2004-01-02 | KSS | -0.095% | -9.5% | 1749 |
| GTI@2004-01-02 |  | 0.091% | 9.1% | 601 |
| AAOI@2013-09-26 | AAOI | 0.086% | 8.6% | 1316 |
| BLI@2004-01-02 | BIG | 0.085% | 8.5% | 2019 |
| CONN@2004-01-02 | CONN | 0.079% | 7.8% | 1346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00815 | -92.8% | 0.7563% | 7.5% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00383 | 134.8% | -0.5160% | -5.1% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.02490 | -19.7% | -0.4910% | -4.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00858 | -51.9% | 0.4447% | 4.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00781 | -55.0% | 0.4298% | 4.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00819 | 51.2% | -0.4199% | -4.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00560 | 68.6% | -0.3842% | -3.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00404 | 84.2% | -0.3405% | -3.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00361 | 92.7% | -0.3344% | -3.3% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.00872 | -37.2% | 0.3243% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.11 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **86,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
