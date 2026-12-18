# r2_fc10_cash_vs_accrual_growth__accpart

The accrual part alone: -SUR((net_income_q - cfo_q) / assets[1]), all firms; held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -29% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.59 |
| residual Sharpe after momentum and reversal | 0.76 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.71 |
| rank IC x 100 | 0.21 | 0.19 |
| IC t-stat | 3.74 | 3.18 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.97 |
| Sharpe, gross, best-net half-life | 0.63 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.76** | -0.03 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.69 | 0.76 | -0.03 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.05 | -0.01 | 0.01 | -0.10 | -0.13 | 0.02 | -0.15 | -0.04 | 0.13 | 0.10 | 0.02 | 0.04 | -0.14 | 0.06 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.69 | -0.51% | 1.03% | 8.2% |
| 2 | -0.46 | 0.46 | -0.51% | 0.76% | 6.1% |
| 5 | -0.32 | 0.50 | -0.34% | 0.64% | 5.1% |
| 10 | -0.25 | 0.42 | -0.28% | 0.49% | 3.9% |
| 20 | -0.05 | 0.56 | -0.06% | 0.43% | 3.5% |
| 40 | 0.09 | 0.64 | 0.11% | 0.40% | 3.1% |
| 60 | 0.11 | 0.63 | 0.14% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.12 | 0.08 | 0.07 | 0.08 | 0.09 | 0.08 | 0.08 | 0.10 | 0.11 | 0.10 | 0.08 | 0.10 | 0.11 | 0.10 | 0.13 | 0.11 | 0.10 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.33 | -0.63 | 0.33 | -0.63 | 1.42 | 0.88 |
| 2013 | 0.21 | 1.17 | -0.29 | 1.17 | -0.29 | 1.47 | 0.76 |
| 2014 | 0.18 | 1.14 | -0.21 | 1.14 | -0.21 | -0.46 | -1.11 |
| 2015 | 0.12 | 0.64 | -0.62 | 0.64 | -0.62 | 0.05 | -0.48 |
| 2016 | 0.50 | 2.69 | 1.55 | 2.69 | 1.55 | 2.25 | 1.70 |
| 2017 | 0.24 | 1.23 | -0.09 | 1.23 | -0.09 | 2.15 | 1.64 |
| 2018 | 0.45 | 2.06 | 0.77 | 2.06 | 0.77 | 2.00 | 1.41 |
| 2019 | 0.15 | 0.27 | -1.13 | 0.27 | -1.13 | 0.49 | -0.06 |
| 2020 | -0.18 | -1.98 | -2.86 | -1.98 | -2.86 | -2.78 | -3.16 |
| 2021 | 0.35 | 1.02 | -0.03 | 1.02 | -0.03 | 1.97 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 0.87% against 0.76%).
- Against the market: long side 0.63% a year (Sharpe 0.62), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 83%. Raw: long 8.50%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.38% | 0.59 | 0.30 |
| mid | 35% | 0.27% | 0.39 | 0.32 |
| high | 15% | 0.11% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.060% | 7.8% | 878 |
| EDMC@2009-10-02 | EDMC | -0.057% | -7.5% | 106 |
| GME@2004-01-02 | GME | -0.055% | -7.3% | 2087 |
| EBAY@2004-01-02 | EBAY | -0.037% | -4.8% | 2344 |
| FSLR@2006-11-17 | FSLR | -0.036% | -4.8% | 2270 |
| MGNX@2013-10-10 | MGNX | -0.034% | -4.4% | 1397 |
| FLGT@2016-09-29 | FLGT | -0.033% | -4.4% | 403 |
| CLF@2004-01-02 | CLF | -0.030% | -4.0% | 1978 |
| ITCI@2014-01-31 | ITCI | -0.030% | -3.9% | 1441 |
| CWEI@2004-01-02 |  | 0.029% | 3.8% | 813 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01374 | 18.5% | 0.2548% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2510% | -3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00217 | 103.9% | -0.2258% | -3.0% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00344 | -49.1% | -0.1689% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1670% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1644% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00105 | 151.2% | 0.1594% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1544% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00133 | 114.4% | 0.1524% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1411% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.24 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **47,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
