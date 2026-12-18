# r2_fs78_opinc_reclass_shift__ctrl_nonop

Control: minus (op_income_ttm - pretax_income_ttm) / revenue_ttm, whole universe: low expense below the operating line long.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.50% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.38 |
| residual Sharpe after momentum and reversal | 0.89 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.43 |
| rank IC x 100 | 0.33 | 0.29 |
| IC t-stat | 3.56 | 2.82 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.11 |
| Sharpe, gross, best-net half-life | 0.74 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.15 |
| best-net half-life | 2 | 2 |
| style R² | 0.44 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.89** | 0.11 | -0.12 | 0.13 |
| unsmoothed (h0) | 0.74 | 0.89 | 0.11 | -0.12 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.17 | 0.05 | 0.02 | 0.04 | -0.16 | 0.23 | 0.25 | 0.22 | 0.03 | -0.16 | -0.32 | -0.14 | -0.58 | 0.07 | 0.44 | 1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.74 | 0.82% | 0.32% | 2.5% |
| 2 | 0.45 | 0.74 | 0.85% | 0.29% | 2.3% |
| 5 | 0.45 | 0.73 | 0.85% | 0.28% | 2.2% |
| 10 | 0.44 | 0.71 | 0.84% | 0.28% | 2.2% |
| 20 | 0.42 | 0.69 | 0.82% | 0.27% | 2.2% |
| 40 | 0.41 | 0.68 | 0.80% | 0.27% | 2.1% |
| 60 | 0.41 | 0.67 | 0.80% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.33 | 0.33 | 0.32 | 0.31 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -2.65 | -3.02 | -2.65 | -3.02 | -2.69 | -3.03 |
| 2013 | -0.45 | -1.46 | -1.89 | -1.46 | -1.89 | -1.52 | -1.93 |
| 2014 | 0.39 | 0.59 | 0.26 | 0.59 | 0.26 | 0.60 | 0.28 |
| 2015 | 0.68 | 2.67 | 2.36 | 2.67 | 2.36 | 2.73 | 2.44 |
| 2016 | 0.09 | -0.29 | -0.60 | -0.29 | -0.60 | -0.29 | -0.58 |
| 2017 | 0.48 | 0.90 | 0.56 | 0.90 | 0.56 | 0.93 | 0.60 |
| 2018 | 1.20 | 3.15 | 2.82 | 3.15 | 2.82 | 3.13 | 2.81 |
| 2019 | 0.19 | 0.29 | -0.06 | 0.29 | -0.06 | 0.25 | -0.07 |
| 2020 | 0.66 | 1.97 | 1.77 | 1.97 | 1.77 | 1.99 | 1.80 |
| 2021 | 0.41 | 0.68 | 0.34 | 0.68 | 0.34 | 0.63 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 13% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.47% against 1.39%).
- Against the market: long side 0.90% a year (Sharpe 0.47), short side 0.49% (Sharpe 0.31; positive = its names lagged the market); long share 65%. Raw: long 8.77%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.10% | 1.01 | 0.33 |
| mid | -8% | -0.11% | -0.11 | 0.33 |
| high | 29% | 0.40% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.090% | -6.5% | 1826 |
| STRP@2013-08-01 |  | 0.080% | 5.8% | 565 |
| IMMU@2004-01-02 |  | -0.063% | -4.5% | 926 |
| MARA@2014-07-28 | MARA | 0.061% | 4.4% | 251 |
| TASR@2004-01-02 | AXON | 0.057% | 4.1% | 2266 |
| TDG@2006-03-15 | TDG | -0.055% | -3.9% | 2517 |
| ARWR@2004-09-03 | ARWR | 0.055% | 3.9% | 1429 |
| MELI@2007-08-10 | MELI | 0.054% | 3.9% | 2517 |
| HZNP@2011-07-28 | HZNP | -0.053% | -3.8% | 2016 |
| SGMS@2004-01-02 | SGMS | -0.050% | -3.6% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00215 | 151.2% | 0.3246% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00179 | 172.2% | 0.3084% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00137 | 170.8% | -0.2341% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00189 | 97.6% | -0.1846% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00198 | -92.8% | 0.1832% | 1.3% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00205 | -84.5% | -0.1734% | -1.2% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00183 | 92.8% | -0.1697% | -1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00194 | -86.4% | -0.1676% | -1.2% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00166 | 99.8% | -0.1659% | -1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00159 | 101.1% | 0.1608% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.21 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **39,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
