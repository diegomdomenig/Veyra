# r2_ps31_ats_signed_move__1530_rk

__1530_reg with g = 3 R(tsz).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.19 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -2.18 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 1.17 |
| residual Sharpe after momentum and reversal | 1.23 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 1.09 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.59 | 0.16 |
| P&L t-stat, gross, unsmoothed | 3.76 | 3.83 |
| Sharpe, gross, best-net half-life | 0.23 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.23** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.19 | 1.23 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.40 | -0.03 | -0.06 | 0.24 | 0.36 | -0.11 | 0.13 | 0.06 | -0.21 | -0.11 | -0.25 | -0.13 | 0.22 | 0.32 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.19 | 1.19 | -9.83% | 11.01% | 87.4% |
| 2 | -4.18 | 0.92 | -5.34% | 6.27% | 49.7% |
| 5 | -2.78 | 0.69 | -3.68% | 4.33% | 34.4% |
| 10 | -2.01 | 0.51 | -2.73% | 3.18% | 25.2% |
| 20 | -1.42 | 0.34 | -2.06% | 2.31% | 18.3% |
| 40 | -0.93 | 0.28 | -1.50% | 1.70% | 13.5% |
| 60 | -0.74 | 0.23 | -1.29% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | -0.10 | -0.04 | -0.05 | 0.01 | -0.01 | -0.04 | -0.04 | -0.06 | -0.01 | -0.02 | 0.00 | -0.02 | -0.08 | -0.07 | -0.02 | 0.03 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 1.08 | -11.46 | 1.08 | -11.46 | -1.66 | -3.01 |
| 2013 | 0.15 | 2.03 | -10.56 | 2.03 | -10.56 | 0.54 | -0.89 |
| 2014 | -0.23 | -0.71 | -11.76 | -0.71 | -11.76 | -1.43 | -2.59 |
| 2015 | -0.10 | 0.60 | -9.89 | 0.60 | -9.89 | -0.39 | -1.50 |
| 2016 | -0.04 | 0.77 | -9.55 | 0.77 | -9.55 | 0.70 | -0.42 |
| 2017 | 0.26 | 2.69 | -8.89 | 2.69 | -8.89 | 1.04 | -0.14 |
| 2018 | 0.24 | 3.47 | -7.76 | 3.47 | -7.76 | 0.34 | -0.74 |
| 2019 | -0.16 | 0.48 | -10.29 | 0.48 | -10.29 | 0.26 | -0.85 |
| 2020 | -0.12 | -0.26 | -6.24 | -0.26 | -6.24 | 0.68 | 0.06 |
| 2021 | 0.46 | 2.83 | -4.00 | 2.83 | -4.00 | 1.13 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.24% against 1.43%).
- Against the market: long side 0.51% a year (Sharpe 0.67), short side 0.92% (Sharpe 1.36; positive = its names lagged the market); long share 36%. Raw: long 8.40%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.78% | 1.01 | 0.33 |
| mid | 24% | 0.34% | 0.46 | 0.34 |
| high | 22% | 0.31% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.036% | 2.5% | 2213 |
| LCI@2004-01-02 | LCI | 0.036% | 2.5% | 1567 |
| GTT@2013-06-17 | GTT | 0.033% | 2.3% | 783 |
| UNT@2004-01-02 | UNT | -0.032% | -2.3% | 1929 |
| RETA@2016-05-26 | RETA | 0.029% | 2.1% | 801 |
| CPS@2013-10-17 | CPS | 0.028% | 1.9% | 1392 |
| UIS@2004-01-02 | UIS | 0.027% | 1.9% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.027% | -1.9% | 1789 |
| TSLA@2010-06-29 | TSLA | 0.026% | 1.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.026% | 1.8% | 1977 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1897% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1853% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1326% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00083 | 151.2% | 0.1261% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00108 | 108.0% | 0.1168% | 0.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00133 | 85.2% | 0.1134% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00110 | 99.8% | -0.1093% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00100 | 109.7% | 0.1092% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1065% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00077 | 134.8% | 0.1043% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **29,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
