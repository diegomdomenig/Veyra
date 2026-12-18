# r2_pa27_pci_pairs__1530

PA27 with M^ after a provisional Kalman update on the spread at 15:30 of t (logp_1530 of both legs).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.91 |
| residual Sharpe after momentum and reversal | 1.18 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.88 |
| rank IC x 100 | -0.06 | -0.10 |
| IC t-stat | -0.45 | -0.72 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.59 |
| Sharpe, gross, best-net half-life | 0.31 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **1.18** | -0.30 | 0.31 | 0.57 |
| unsmoothed (h0) | 0.95 | 1.18 | -0.30 | 0.31 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.15 | -0.03 | 0.04 | 0.05 | -0.80 | -0.02 | -0.33 | -0.25 | 0.33 | 0.34 | 0.24 | 0.26 | -0.28 | 0.73 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.95 | -1.29% | 3.28% | 26.1% |
| 2 | -0.02 | 0.75 | -0.04% | 1.57% | 12.5% |
| 5 | -0.04 | 0.54 | -0.09% | 1.13% | 8.9% |
| 10 | -0.03 | 0.43 | -0.07% | 0.88% | 7.0% |
| 20 | 0.02 | 0.36 | 0.04% | 0.66% | 5.2% |
| 40 | 0.04 | 0.31 | 0.10% | 0.50% | 4.0% |
| 60 | 0.02 | 0.27 | 0.07% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.20 | -0.19 | -0.23 | -0.25 | -0.25 | -0.23 | -0.23 | -0.23 | -0.26 | -0.27 | -0.27 | -0.29 | -0.30 | -0.31 | -0.32 | -0.31 | -0.31 | -0.30 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.74 | 0.09 | 1.74 | 0.09 | 0.93 | 0.67 |
| 2013 | -0.02 | 0.98 | -2.26 | 0.98 | -2.26 | 0.60 | 0.07 |
| 2014 | 0.07 | 0.86 | -2.04 | 0.86 | -2.04 | 0.74 | 0.24 |
| 2015 | -0.70 | -0.61 | -2.65 | -0.61 | -2.65 | -1.23 | -1.58 |
| 2016 | 0.28 | 1.69 | -0.39 | 1.69 | -0.39 | 1.23 | 0.88 |
| 2017 | 0.23 | 2.10 | -0.57 | 2.10 | -0.57 | 0.79 | 0.34 |
| 2018 | -0.70 | -0.86 | -3.44 | -0.86 | -3.44 | -0.87 | -1.30 |
| 2019 | 0.02 | 0.66 | -1.11 | 0.66 | -1.11 | 1.05 | 0.76 |
| 2020 | 0.36 | 1.90 | 1.19 | 1.90 | 1.19 | 0.44 | 0.29 |
| 2021 | -0.22 | 0.84 | -0.74 | 0.84 | -0.74 | -0.17 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.15% against 2.24%).
- Against the market: long side 1.66% a year (Sharpe 0.98), short side 0.58% (Sharpe 0.39; positive = its names lagged the market); long share 74%. Raw: long 9.54%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.25% | 1.26 | 0.28 |
| mid | 17% | 0.37% | 0.35 | 0.33 |
| high | 28% | 0.62% | 0.54 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.053% | 2.4% | 1260 |
| SAH@2004-01-02 | SAH | 0.051% | 2.3% | 2306 |
| RRR@2016-04-27 | RRR | -0.049% | -2.2% | 958 |
| TGI@2004-01-02 | TGI | 0.045% | 2.0% | 1341 |
| X@2004-01-02 | X | -0.042% | -1.9% | 2459 |
| ROLL@2005-08-10 | ROLL | 0.040% | 1.8% | 2370 |
| CLVS@2011-11-16 | CLVS | 0.036% | 1.6% | 909 |
| ENPH@2012-03-30 | ENPH | -0.035% | -1.6% | 535 |
| PVAC@2016-12-28 | PVAC | 0.035% | 1.6% | 365 |
| PBYI@2012-10-19 | PBYI | 0.034% | 1.5% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00126 | 295.4% | 0.3733% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00224 | 119.6% | 0.2682% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00173 | 146.0% | 0.2522% | 1.1% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00475 | 38.1% | -0.1810% | -0.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00242 | -61.3% | -0.1481% | -0.7% |  |
| 2020-03-24 | AXL@2004-01-02 | AXL | 0.00315 | 46.6% | 0.1466% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00186 | 76.2% | 0.1418% | 0.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00171 | -82.8% | 0.1417% | 0.6% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00165 | 83.0% | 0.1368% | 0.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00204 | 66.3% | -0.1350% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.03 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **67,825**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
