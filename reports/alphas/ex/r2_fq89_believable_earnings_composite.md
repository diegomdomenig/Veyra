# r2_fq89_believable_earnings_composite

Believable earnings: mean within-industry rank of CBOP / A_lag (FQ2a), 12-quarter cash backing (FQ29a), tax-backed earnings (FQ67a), -stock-pay burden (FQ4a), -loss frequency (FQ26a) and -serial special items (FQ15a), at least 3 present; ex-financials (variant a).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 12% / 37% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | -0.03 |
| residual Sharpe after momentum and reversal | 0.35 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.10 |
| rank IC x 100 | 0.39 | 0.73 |
| IC t-stat | 3.97 | 4.06 |
| P&L t-stat, gross, unsmoothed | 0.66 | -0.08 |
| Sharpe, gross, best-net half-life | 0.24 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.19 |
| best-net half-life | 0 | 60 |
| style R² | 0.48 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.35** | -0.09 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.24 | 0.35 | -0.09 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.48 | -0.00 | 0.07 | -0.30 | -0.22 | 0.06 | -0.22 | 0.17 | 0.28 | 0.15 | 0.55 | 0.24 | -0.25 | 0.48 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.24 | -0.21% | 0.41% | 3.2% |
| 2 | -0.14 | 0.16 | -0.26% | 0.32% | 2.5% |
| 5 | -0.16 | 0.13 | -0.30% | 0.29% | 2.3% |
| 10 | -0.19 | 0.10 | -0.35% | 0.28% | 2.2% |
| 20 | -0.21 | 0.08 | -0.37% | 0.27% | 2.1% |
| 40 | -0.17 | 0.11 | -0.31% | 0.26% | 2.1% |
| 60 | -0.15 | 0.14 | -0.26% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.33 | 0.33 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.08 | -0.59 | -0.08 | -0.59 | -0.08 | -0.59 |
| 2013 | 0.32 | -0.45 | -0.98 | -0.45 | -0.98 | -0.45 | -0.98 |
| 2014 | 0.59 | -0.03 | -0.50 | -0.03 | -0.50 | -0.03 | -0.50 |
| 2015 | 0.51 | 0.96 | 0.55 | 0.96 | 0.55 | 0.96 | 0.55 |
| 2016 | 0.46 | 1.52 | 1.13 | 1.52 | 1.13 | 1.52 | 1.13 |
| 2017 | 0.37 | -0.63 | -1.02 | -0.63 | -1.02 | -0.63 | -1.02 |
| 2018 | 0.60 | 1.05 | 0.66 | 1.05 | 0.66 | 1.05 | 0.66 |
| 2019 | 0.04 | -0.59 | -1.03 | -0.59 | -1.03 | -0.59 | -1.03 |
| 2020 | -0.57 | -1.68 | -1.94 | -1.68 | -1.94 | -1.68 | -1.94 |
| 2021 | 1.25 | 2.33 | 2.08 | 2.33 | 2.08 | 2.33 | 2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -86% of the gross P&L (12% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.64% against 0.44%).
- Against the market: long side 0.26% a year (Sharpe 0.24), short side 0.15% (Sharpe 0.11; positive = its names lagged the market); long share 63%. Raw: long 8.14%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | 0.83% | 0.90 | 0.32 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | -89% | -0.40% | -0.48 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.060% | -13.6% | 2478 |
| CD@2004-01-02 | CAR | 0.053% | 11.9% | 2517 |
| UBNT@2011-10-14 | UI | 0.052% | 11.8% | 2307 |
| ALNY@2004-05-28 | ALNY | -0.046% | -10.3% | 2517 |
| MANH@2004-01-02 | MANH | 0.043% | 9.8% | 2480 |
| MED@2004-01-02 | MED | 0.043% | 9.6% | 2465 |
| STRP@2013-08-01 |  | 0.042% | 9.5% | 565 |
| ALEX@2004-01-02 | MATX | 0.038% | 8.7% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.038% | -8.6% | 1595 |
| AXSM@2015-11-19 | AXSM | 0.038% | 8.6% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2296% | 5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2230% | -5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1573% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00103 | 151.2% | 0.1553% | 3.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00205 | 70.5% | 0.1445% | 3.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00130 | 108.3% | 0.1412% | 3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00127 | 110.5% | -0.1403% | -3.2% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00200 | -69.2% | -0.1383% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1374% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1314% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.39 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **88,601**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
