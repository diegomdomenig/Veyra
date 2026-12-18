# r2_sh4_svr_trend__s126_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (126, 252), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.79** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.77 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.90 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.37 |
| Sharpe, net, traded one session later | 1.30 |
| Sharpe, net of the cost model ($100M) | 0.98 |
| annual return, net of 5 bps | 1.92% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.79 | 1.39 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 1.23 | 1.06 |
| residual Sharpe after momentum and reversal | 1.77 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.90 | 1.40 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 1.97 | 1.70 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.75 |
| Sharpe, gross, best-net half-life | 1.79 | 1.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.37 | 1.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.23 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.79 | **1.77** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 1.23 | 1.23 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.10 | 0.05 | 0.07 | 0.02 | -0.18 | 0.06 | -0.12 | -0.27 | 0.15 | -0.23 | -0.03 | -0.14 | -0.03 | -0.00 | 0.23 | 1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 1.23 | 0.79% | 0.61% | 4.9% |
| 2 | 0.77 | 1.30 | 1.03% | 0.46% | 3.6% |
| 5 | 0.91 | 1.41 | 1.21% | 0.41% | 3.2% |
| 10 | 1.03 | 1.51 | 1.37% | 0.38% | 3.0% |
| 20 | 1.19 | 1.64 | 1.59% | 0.36% | 2.8% |
| 40 | 1.37 | 1.79 | 1.92% | 0.34% | 2.7% |
| 60 | 1.36 | 1.76 | 1.99% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.25 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 2.51 | 2.06 | 1.90 | 1.24 | 2.51 | 2.06 |
| 2023 | 0.06 | 1.09 | 0.69 | 0.54 | -0.08 | 1.09 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.79

- Top 1% of name-days: 21% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.90 (return a year 2.55% against 2.52%).
- Against the market: long side 1.62% a year (Sharpe 2.13), short side 0.90% (Sharpe 1.03; positive = its names lagged the market); long share 64%. Raw: long 2.51%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.11% | 0.87 | 0.33 |
| mid | 37% | 0.94% | 0.79 | 0.34 |
| high | 19% | 0.47% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.129% | -5.1% | 501 |
| CVNA@2017-04-28 | CVNA | 0.128% | 5.1% | 481 |
| SI@2019-11-07 | SI | 0.113% | 4.5% | 314 |
| HYFM@2020-12-10 | HYFM | -0.111% | -4.4% | 125 |
| W@2014-10-02 | W | 0.097% | 3.9% | 501 |
| IMGN@2004-01-02 | IMGN | 0.087% | 3.5% | 210 |
| AEHR@2004-01-02 | AEHR | -0.085% | -3.4% | 501 |
| AI@2020-12-09 | AI | -0.083% | -3.3% | 501 |
| TXG@2019-09-12 | TXG | 0.082% | 3.3% | 501 |
| TGTX@2013-05-30 | TGTX | 0.081% | 3.2% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00081 | 268.1% | -0.2159% | -4.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00069 | 259.7% | -0.1784% | -3.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00078 | 165.7% | 0.1300% | 2.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00097 | 124.8% | -0.1215% | -2.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00059 | 198.9% | 0.1172% | 2.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00103 | 82.8% | 0.0851% | 1.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00122 | 69.3% | -0.0848% | -1.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00097 | 87.5% | -0.0845% | -1.7% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00126 | 63.4% | 0.0796% | 1.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00069 | 109.2% | 0.0752% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.23

- Top 1% of name-days: -1% of the gross P&L (10% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 1.97% against 1.66%).
- Against the market: long side 1.19% a year (Sharpe 1.67), short side 0.49% (Sharpe 0.62; positive = its names lagged the market); long share 71%. Raw: long 2.08%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.64% | 0.54 | 0.33 |
| mid | 26% | 0.43% | 0.40 | 0.34 |
| high | 35% | 0.58% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.170% | -10.2% | 501 |
| CVNA@2017-04-28 | CVNA | 0.104% | 6.3% | 481 |
| GSAH@2018-07-30 | VRT | 0.087% | 5.3% | 501 |
| HYFM@2020-12-10 | HYFM | -0.085% | -5.1% | 125 |
| PRVB@2018-07-24 |  | -0.082% | -5.0% | 81 |
| IMGN@2004-01-02 | IMGN | 0.080% | 4.9% | 210 |
| EBIX@2004-01-02 | EBIX | 0.080% | 4.8% | 482 |
| AEHR@2004-01-02 | AEHR | -0.079% | -4.8% | 501 |
| AI@2020-12-09 | AI | -0.077% | -4.6% | 501 |
| W@2014-10-02 | W | 0.076% | 4.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00099 | 268.1% | -0.2663% | -8.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00071 | 259.7% | -0.1847% | -5.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00089 | 124.8% | -0.1113% | -3.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00063 | 165.7% | 0.1051% | 3.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00106 | 81.8% | -0.0869% | -2.6% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00098 | -80.4% | -0.0791% | -2.4% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00092 | 82.8% | 0.0763% | 2.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00094 | 79.2% | -0.0741% | -2.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00088 | 82.5% | 0.0724% | 2.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00078 | 87.8% | 0.0688% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.21 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **4,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
