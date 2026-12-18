# r2_fs42_bb_price_anchor__ctrl_int

Control: buyback_ttm / mcap of t-1 (clipped to [0, 0.2]) among anchor names: buyback yield on the same names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.72 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 21% / 5% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.75 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 0.72 | 0.67 |
| residual Sharpe after momentum and reversal | 1.02 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.71 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.25 | -0.28 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.17 |
| Sharpe, gross, best-net half-life | 0.76 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.56 |
| best-net half-life | 10 | 40 |
| style R² | 0.28 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **1.02** | -0.26 | 0.03 | 0.21 |
| unsmoothed (h0) | 0.72 | 0.94 | -0.27 | 0.06 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.15 | -0.09 | 0.01 | -0.05 | 0.14 | -0.43 | -0.01 | -0.27 | -0.07 | 0.21 | 0.24 | 0.25 | 0.23 | -0.19 | 0.28 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.72 | 0.83% | 0.89% | 7.1% |
| 2 | 0.44 | 0.75 | 1.16% | 0.58% | 4.6% |
| 5 | 0.49 | 0.77 | 1.27% | 0.47% | 3.8% |
| 10 | 0.50 | 0.76 | 1.28% | 0.41% | 3.2% |
| 20 | 0.50 | 0.75 | 1.23% | 0.35% | 2.8% |
| 40 | 0.47 | 0.70 | 1.10% | 0.30% | 2.4% |
| 60 | 0.43 | 0.66 | 0.99% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.48 | 0.15 | 0.21 | -0.33 | 0.68 | 0.38 |
| 2013 | 0.18 | 2.92 | 2.54 | 2.75 | 2.16 | 3.03 | 2.67 |
| 2014 | 0.26 | 0.03 | -0.35 | 0.38 | -0.19 | -0.11 | -0.45 |
| 2015 | -0.26 | -0.80 | -1.12 | -0.94 | -1.43 | -0.71 | -1.00 |
| 2016 | 0.06 | 1.73 | 1.39 | 1.60 | 1.06 | 1.65 | 1.35 |
| 2017 | -0.07 | 0.27 | -0.04 | 0.20 | -0.24 | 0.24 | -0.05 |
| 2018 | -0.16 | -0.18 | -0.48 | -0.09 | -0.56 | -0.25 | -0.53 |
| 2019 | 0.02 | 1.55 | 1.29 | 1.32 | 0.93 | 1.51 | 1.26 |
| 2020 | -0.15 | 0.79 | 0.59 | 1.03 | 0.75 | 0.70 | 0.52 |
| 2021 | -0.06 | 1.32 | 1.07 | 1.07 | 0.67 | 1.36 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 75% of the gross P&L (21% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.84% against 2.00%).
- Against the market: long side 1.60% a year (Sharpe 0.62), short side 0.39% (Sharpe 0.16; positive = its names lagged the market); long share 81%. Raw: long 9.48%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.88% | -0.53 | 0.24 |
| mid | 53% | 1.06% | 0.66 | 0.32 |
| high | 91% | 1.82% | 0.97 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.313% | 15.7% | 1592 |
| SIGI@2004-01-02 | SIGI | -0.226% | -11.3% | 2517 |
| STX@2004-01-02 | STX | 0.171% | 8.5% | 2307 |
| COST@2004-01-02 | COST | -0.150% | -7.5% | 2517 |
| ORCL@2004-01-02 | ORCL | 0.141% | 7.1% | 2517 |
| FBP@2004-01-02 | FBP | -0.137% | -6.9% | 1218 |
| UEIC@2004-01-02 | UEIC | -0.130% | -6.5% | 2217 |
| EBAY@2004-01-02 | EBAY | 0.128% | 6.4% | 1490 |
| AAWW@2006-05-31 | AAWW | -0.121% | -6.1% | 2431 |
| KLIC@2004-01-02 | KLIC | 0.118% | 5.9% | 1743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01792 | 50.4% | 0.9039% | 4.5% |  |
| 2021-01-26 | DDS@2004-01-02 | DDS | 0.02801 | 19.8% | 0.5551% | 2.8% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00999 | -52.5% | 0.5248% | 2.6% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.01730 | -28.1% | 0.4871% | 2.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00768 | 55.7% | 0.4279% | 2.1% |  |
| 2020-03-17 | AAWW@2006-05-31 | AAWW | -0.01592 | 26.6% | -0.4237% | -2.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00547 | 76.6% | 0.4191% | 2.1% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.00962 | -41.2% | 0.3966% | 2.0% |  |
| 2020-03-13 | ORCL@2004-01-02 | ORCL | 0.01874 | 20.4% | 0.3829% | 1.9% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01066 | 35.8% | 0.3818% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.82% against 1.97%).
- Against the market: long side 1.69% a year (Sharpe 0.63), short side 0.26% (Sharpe 0.10; positive = its names lagged the market); long share 87%. Raw: long 9.58%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.88% | -0.51 | 0.24 |
| mid | 45% | 0.89% | 0.52 | 0.31 |
| high | 100% | 1.96% | 0.98 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.356% | 18.1% | 1392 |
| SIGI@2004-01-02 | SIGI | -0.196% | -10.0% | 2218 |
| COST@2004-01-02 | COST | -0.185% | -9.4% | 1870 |
| ORCL@2004-01-02 | ORCL | 0.152% | 7.7% | 2517 |
| EBAY@2004-01-02 | EBAY | 0.152% | 7.7% | 1365 |
| CFR@2004-01-02 | CFR | -0.147% | -7.5% | 1405 |
| STX@2004-01-02 | STX | 0.140% | 7.1% | 1763 |
| UEIC@2004-01-02 | UEIC | -0.131% | -6.6% | 2004 |
| QCOM@2004-01-02 | QCOM | 0.120% | 6.1% | 1493 |
| FBP@2004-01-02 | FBP | -0.119% | -6.1% | 787 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01750 | 50.4% | 0.8827% | 4.5% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01326 | -52.5% | 0.6965% | 3.5% |  |
| 2017-02-09 | VSTO@2015-02-10 | VSTO | 0.03631 | -18.6% | -0.6757% | -3.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01090 | 55.7% | 0.6069% | 3.1% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.02109 | 27.0% | 0.5699% | 2.9% |  |
| 2021-01-26 | DDS@2004-01-02 | DDS | 0.02745 | 19.8% | 0.5441% | 2.8% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01474 | -35.2% | -0.5184% | -2.6% |  |
| 2020-03-13 | AAON@2004-01-02 | AAON | -0.01967 | 26.2% | -0.5162% | -2.6% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.01784 | -28.1% | 0.5021% | 2.6% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01268 | 38.4% | 0.4867% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **56,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
