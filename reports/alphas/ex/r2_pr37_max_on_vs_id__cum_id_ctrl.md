# r2_pr37_max_on_vs_id__cum_id_ctrl

Control: minus the 21-session intraday log return (no MAX).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 1.17% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.54 |
| residual Sharpe after momentum and reversal | 0.41 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.56 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 0.50 | 0.20 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.75 |
| Sharpe, gross, best-net half-life | 0.74 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.42 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.41** | -0.06 | 0.67 | 0.55 |
| unsmoothed (h0) | 0.82 | 0.41 | -0.06 | 0.67 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.05 | -0.14 | 0.07 | 0.27 | -0.23 | -0.46 | -0.05 | -0.29 | 0.15 | 0.24 | 0.16 | 0.18 | -0.02 | 0.42 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.82 | -1.10% | 3.63% | 28.8% |
| 2 | 0.20 | 0.82 | 0.62% | 1.71% | 13.6% |
| 5 | 0.25 | 0.74 | 0.77% | 1.26% | 10.0% |
| 10 | 0.15 | 0.55 | 0.47% | 1.01% | 8.0% |
| 20 | -0.04 | 0.27 | -0.15% | 0.81% | 6.4% |
| 40 | -0.24 | 0.01 | -0.87% | 0.66% | 5.2% |
| 60 | -0.35 | -0.13 | -1.34% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.10 | 0.05 | 0.07 | 0.03 | 0.01 | 0.00 | 0.00 | 0.02 | 0.03 | -0.06 | -0.12 | -0.14 | -0.13 | -0.14 | -0.18 | -0.21 | -0.24 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.48 | 0.36 | 2.48 | 0.36 | 2.28 | 1.52 |
| 2013 | -0.00 | 0.07 | -2.48 | 0.07 | -2.48 | -0.49 | -1.43 |
| 2014 | -0.08 | -0.71 | -2.24 | -0.71 | -2.24 | -1.08 | -1.66 |
| 2015 | -0.31 | 0.07 | -1.40 | 0.07 | -1.40 | -0.08 | -0.62 |
| 2016 | 0.64 | 1.46 | -0.14 | 1.46 | -0.14 | 1.32 | 0.71 |
| 2017 | 0.46 | 1.20 | -0.86 | 1.20 | -0.86 | 0.98 | 0.20 |
| 2018 | -0.46 | -0.20 | -2.02 | -0.20 | -2.02 | -0.59 | -1.25 |
| 2019 | 0.52 | 1.48 | -0.02 | 1.48 | -0.02 | 1.71 | 1.14 |
| 2020 | -0.07 | 1.36 | 0.81 | 1.36 | 0.81 | 1.07 | 0.81 |
| 2021 | -0.07 | 1.27 | 0.32 | 1.27 | 0.32 | 1.88 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 60% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.87% against 2.77%).
- Against the market: long side 1.28% a year (Sharpe 0.68), short side 1.49% (Sharpe 0.80; positive = its names lagged the market); long share 46%. Raw: long 9.16%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.91% | 0.72 | 0.36 |
| mid | 34% | 0.93% | 0.68 | 0.34 |
| high | 33% | 0.93% | 0.63 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.056% | 2.0% | 2055 |
| TGI@2004-01-02 | TGI | 0.054% | 1.9% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.051% | -1.8% | 1951 |
| CRBP@2015-04-16 | CRBP | 0.035% | 1.3% | 859 |
| SAGE@2014-07-18 | SAGE | 0.035% | 1.3% | 1638 |
| LXU@2004-01-02 | LXU | -0.033% | -1.2% | 1592 |
| ECOM@2013-05-23 | ECOM | 0.032% | 1.2% | 673 |
| AG@2010-12-15 | AG | -0.032% | -1.2% | 2245 |
| FSLR@2006-11-17 | FSLR | -0.032% | -1.1% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00152 | 295.4% | -0.4479% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3328% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1767% | 0.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00224 | 78.6% | -0.1759% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1714% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1688% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00141 | 119.6% | 0.1686% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 130.4% | 0.1614% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00117 | 130.0% | 0.1527% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1339% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **18,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
