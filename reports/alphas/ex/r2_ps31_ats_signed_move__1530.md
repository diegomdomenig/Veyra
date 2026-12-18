# r2_ps31_ats_signed_move__1530

PS31 main at 15:30: day t (close t-1 -> 15:30) with its 09:30-15:30 trade size against the same window on earlier days, then t-1, t-2 from full bars.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.48 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.99 |
| residual Sharpe after momentum and reversal | 1.06 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.87 |
| rank IC x 100 | 0.03 | 0.00 |
| IC t-stat | 0.60 | 0.08 |
| P&L t-stat, gross, unsmoothed | 3.32 | 3.36 |
| Sharpe, gross, best-net half-life | 0.19 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **1.06** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.01 | 1.06 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.38 | -0.03 | -0.06 | 0.23 | 0.41 | -0.10 | 0.17 | 0.08 | -0.23 | -0.15 | -0.28 | -0.15 | 0.24 | 0.35 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.48 | 1.01 | -10.56% | 11.57% | 91.8% |
| 2 | -4.26 | 0.79 | -5.76% | 6.58% | 52.2% |
| 5 | -2.83 | 0.59 | -3.95% | 4.52% | 35.9% |
| 10 | -2.09 | 0.41 | -2.98% | 3.31% | 26.3% |
| 20 | -1.52 | 0.24 | -2.29% | 2.40% | 19.1% |
| 40 | -1.00 | 0.20 | -1.69% | 1.77% | 14.1% |
| 60 | -0.77 | 0.19 | -1.41% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.10 | -0.03 | -0.03 | 0.02 | -0.01 | -0.03 | -0.03 | -0.06 | -0.02 | -0.04 | -0.02 | -0.03 | -0.10 | -0.07 | -0.03 | 0.02 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.69 | -12.38 | 0.69 | -12.38 | -1.41 | -2.78 |
| 2013 | 0.14 | 1.68 | -11.20 | 1.68 | -11.20 | 0.11 | -1.35 |
| 2014 | -0.26 | -0.78 | -12.43 | -0.78 | -12.43 | -0.80 | -2.05 |
| 2015 | -0.07 | 0.29 | -10.46 | 0.29 | -10.46 | -0.64 | -1.73 |
| 2016 | -0.07 | 0.65 | -9.87 | 0.65 | -9.87 | 0.37 | -0.78 |
| 2017 | 0.32 | 2.84 | -9.50 | 2.84 | -9.50 | 0.93 | -0.21 |
| 2018 | 0.20 | 2.97 | -9.02 | 2.97 | -9.02 | 0.44 | -0.62 |
| 2019 | -0.12 | 0.48 | -10.81 | 0.48 | -10.81 | 0.12 | -0.99 |
| 2020 | -0.15 | -0.37 | -6.26 | -0.37 | -6.26 | 0.43 | -0.19 |
| 2021 | 0.45 | 2.69 | -4.04 | 2.69 | -4.04 | 1.19 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.03% against 1.26%).
- Against the market: long side 0.58% a year (Sharpe 0.72), short side 0.68% (Sharpe 0.99; positive = its names lagged the market); long share 46%. Raw: long 8.47%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.66% | 0.87 | 0.34 |
| mid | 29% | 0.37% | 0.50 | 0.34 |
| high | 18% | 0.23% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 3.4% | 2215 |
| UIS@2004-01-02 | UIS | 0.036% | 2.8% | 2517 |
| LCI@2004-01-02 | LCI | 0.033% | 2.6% | 1569 |
| GTT@2013-06-17 | GTT | 0.032% | 2.6% | 784 |
| UNT@2004-01-02 | UNT | -0.030% | -2.4% | 1929 |
| SEAS@2013-04-19 | SEAS | -0.030% | -2.4% | 1897 |
| RETA@2016-05-26 | RETA | 0.028% | 2.2% | 802 |
| CLB@2004-01-02 | CLB | -0.026% | -2.0% | 2517 |
| LCC@2005-09-27 | AAL | 0.025% | 2.0% | 2515 |
| INSM@2004-01-02 | INSM | 0.025% | 2.0% | 2019 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2035% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1933% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00120 | 146.0% | 0.1746% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00091 | 151.2% | 0.1374% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1368% | 1.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00131 | 85.2% | 0.1116% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00082 | 134.8% | 0.1105% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1097% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00110 | 99.8% | -0.1096% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00098 | 109.7% | 0.1080% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.02 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **26,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
