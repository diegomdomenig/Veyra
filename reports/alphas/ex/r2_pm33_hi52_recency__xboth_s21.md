# r2_pm33_hi52_recency__xboth_s21

__xboth as of t-22.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.31 |
| residual Sharpe after momentum and reversal | 0.34 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.36 |
| rank IC x 100 | 0.16 | 0.25 |
| IC t-stat | 2.11 | 2.74 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.96 |
| Sharpe, gross, best-net half-life | 0.29 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.28 |
| best-net half-life | 2 | 60 |
| style R² | 0.04 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.34** | 0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.34 | 0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.12 | 0.01 | -0.04 | 0.00 | -0.04 | -0.02 | -0.05 | 0.06 | -0.01 | -0.05 | 0.03 | 0.02 | 0.08 | 0.04 | 0.04 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.40 | -0.88% | 1.17% | 9.3% |
| 2 | -0.40 | 0.29 | -0.53% | 0.67% | 5.4% |
| 5 | -0.41 | 0.18 | -0.55% | 0.54% | 4.3% |
| 10 | -0.44 | 0.09 | -0.59% | 0.46% | 3.7% |
| 20 | -0.48 | -0.00 | -0.66% | 0.40% | 3.2% |
| 40 | -0.48 | -0.04 | -0.67% | 0.36% | 2.9% |
| 60 | -0.43 | -0.02 | -0.61% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.05 | -1.40 | 0.05 | -1.40 | 0.16 | -0.78 |
| 2013 | 0.05 | -0.61 | -2.01 | -0.61 | -2.01 | -0.69 | -1.59 |
| 2014 | 0.01 | -0.78 | -1.87 | -0.78 | -1.87 | -0.40 | -1.10 |
| 2015 | 0.47 | 0.67 | -0.22 | 0.67 | -0.22 | 0.48 | -0.12 |
| 2016 | -0.17 | -0.37 | -1.47 | -0.37 | -1.47 | -0.58 | -1.32 |
| 2017 | 0.12 | 1.61 | 0.39 | 1.61 | 0.39 | 1.64 | 0.87 |
| 2018 | 0.11 | -0.27 | -1.42 | -0.27 | -1.42 | -0.35 | -1.10 |
| 2019 | 0.24 | 0.72 | -0.49 | 0.72 | -0.49 | 0.67 | -0.11 |
| 2020 | 0.09 | 0.23 | -0.49 | 0.23 | -0.49 | -0.22 | -0.72 |
| 2021 | 0.61 | 2.31 | 1.34 | 2.31 | 1.34 | 1.95 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 112% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.55% against 0.54%).
- Against the market: long side 0.25% a year (Sharpe 0.26), short side 0.29% (Sharpe 0.29; positive = its names lagged the market); long share 46%. Raw: long 8.11%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.44% | 0.52 | 0.35 |
| mid | 10% | 0.05% | 0.07 | 0.34 |
| high | 8% | 0.04% | 0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.048% | 8.9% | 1951 |
| TSLA@2010-06-29 | TSLA | -0.041% | -7.7% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.036% | 6.6% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.033% | 6.0% | 2013 |
| BCEI@2011-12-15 |  | -0.032% | -5.9% | 1590 |
| VSTO@2015-02-10 | VSTO | 0.032% | 5.9% | 1491 |
| ENPH@2012-03-30 | ENPH | -0.031% | -5.7% | 989 |
| WFR@2004-01-02 | SUNE | -0.029% | -5.5% | 671 |
| DNJR@2018-03-20 | BTBT | 0.029% | 5.3% | 190 |
| SGY@2004-01-02 | SGY | -0.028% | -5.2% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3181% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00170 | 145.0% | -0.2470% | -4.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00148 | 140.1% | -0.2080% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00134 | 146.0% | 0.1958% | 3.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00155 | 87.3% | -0.1353% | -2.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00121 | 109.7% | 0.1330% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1272% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00083 | 151.2% | 0.1256% | 2.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00190 | -66.0% | 0.1255% | 2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00146 | 85.3% | -0.1245% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.02 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **27,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
