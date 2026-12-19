# r2_pa59_ll_overnight_peer_gap__on1530

PA59, the unfilled overnight news: (b x the peers' overnight residual into t - the stock's residual from the close of t-1 to 15:30 of t) / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.83 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 28.1% |
| cost-model cost a year | 9.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.97% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.53 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.26 |
| residual Sharpe after momentum and reversal | 0.39 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.56 |
| rank IC x 100 | 0.55 | 0.51 |
| IC t-stat | 3.16 | 2.53 |
| P&L t-stat, gross, unsmoothed | 1.70 | 0.79 |
| Sharpe, gross, best-net half-life | 0.56 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.28 |
| best-net half-life | 20 | 40 |
| style R² | 0.69 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.39** | 0.02 | 0.77 | 0.57 |
| unsmoothed (h0) | 0.60 | 0.34 | 0.04 | 0.28 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.36 | 0.05 | -0.11 | 0.08 | 0.23 | -0.33 | -0.70 | -0.07 | -0.29 | 0.18 | 0.29 | 0.18 | 0.20 | -0.03 | 0.69 | -2.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.03 | 0.60 | -15.44% | 17.04% | 135.2% |
| 2 | -1.83 | 0.86 | -6.96% | 9.96% | 79.1% |
| 5 | -0.92 | 0.85 | -3.64% | 6.76% | 53.7% |
| 10 | -0.54 | 0.78 | -2.13% | 4.91% | 39.0% |
| 20 | -0.42 | 0.56 | -1.64% | 3.55% | 28.1% |
| 40 | -0.44 | 0.28 | -1.73% | 2.59% | 20.5% |
| 60 | -0.49 | 0.13 | -1.92% | 2.18% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.08 | -0.08 | 0.07 | -0.21 | -0.12 | -0.01 | -0.07 | -0.05 | -0.24 | -0.11 | 0.10 | 0.08 | 0.10 | -0.14 | -0.13 | 0.06 | 0.01 | -0.05 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.72 | -4.34 | -0.31 | -11.43 | 1.70 | 0.04 |
| 2013 | 0.18 | 1.30 | -5.30 | 0.22 | -11.30 | 0.44 | -1.49 |
| 2014 | 0.53 | -0.13 | -4.41 | 0.05 | -8.87 | -0.70 | -2.03 |
| 2015 | 0.80 | 1.11 | -2.94 | 0.89 | -6.78 | -0.45 | -1.61 |
| 2016 | 1.36 | 1.89 | -1.84 | 2.58 | -3.99 | 1.85 | 0.50 |
| 2017 | 0.98 | 1.49 | -4.04 | 1.91 | -7.69 | 0.47 | -1.23 |
| 2018 | 0.22 | 1.80 | -2.98 | 1.04 | -7.93 | 0.12 | -1.35 |
| 2019 | 0.41 | -0.71 | -4.63 | -0.25 | -7.99 | 0.74 | -0.70 |
| 2020 | 0.53 | 1.53 | 0.38 | 0.36 | -2.18 | 1.12 | 0.67 |
| 2021 | 0.60 | 0.27 | -1.83 | 0.59 | -3.92 | 0.40 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 33% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.32% against 3.26%).
- Against the market: long side 1.49% a year (Sharpe 0.75), short side 1.76% (Sharpe 0.91; positive = its names lagged the market); long share 46%. Raw: long 9.37%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.67% | 1.16 | 0.32 |
| mid | 30% | 0.97% | 0.63 | 0.34 |
| high | 19% | 0.62% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.042% | -1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.041% | -1.2% | 1340 |
| ASPS@2009-08-10 | ASPS | -0.034% | -1.1% | 2043 |
| KOP@2006-02-01 | KOP | 0.033% | 1.0% | 2505 |
| SUPN@2012-05-01 | SUPN | 0.032% | 1.0% | 1509 |
| CSTM@2013-05-23 | CSTM | 0.029% | 0.9% | 1443 |
| HNI@2004-01-02 | HNI | 0.028% | 0.9% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.028% | -0.9% | 2391 |
| GES@2004-01-02 | GES | 0.028% | 0.9% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 0.9% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1993% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1642% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00163 | 99.8% | 0.1627% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00130 | 119.6% | 0.1555% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1550% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1384% | -0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00227 | -58.4% | -0.1327% | -0.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00175 | 73.9% | 0.1295% | 0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00135 | 96.0% | -0.1293% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00143 | 89.7% | -0.1281% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.90% against 1.85%).
- Against the market: long side 0.72% a year (Sharpe 0.45), short side 1.13% (Sharpe 0.70; positive = its names lagged the market); long share 39%. Raw: long 8.60%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.78% | 1.42 | 0.32 |
| mid | 11% | 0.20% | 0.15 | 0.34 |
| high | -7% | -0.13% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.048% | -2.6% | 2039 |
| GES@2004-01-02 | GES | 0.043% | 2.3% | 2517 |
| MBI@2004-01-02 | MBI | -0.038% | -2.1% | 2517 |
| BAS@2005-12-09 | BAS | -0.037% | -2.0% | 1255 |
| Z@2011-07-20 | Z | -0.032% | -1.7% | 2192 |
| KOP@2006-02-01 | KOP | 0.028% | 1.5% | 2501 |
| HNI@2004-01-02 | HNI | 0.028% | 1.5% | 2517 |
| IGT@2004-01-02 | IGT | 0.027% | 1.5% | 2517 |
| ITRI@2004-01-02 | ITRI | 0.026% | 1.4% | 2515 |
| TRGP@2010-12-07 | TRGP | -0.026% | -1.4% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2317% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2192% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00168 | 108.0% | 0.1811% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00165 | 92.6% | 0.1527% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1462% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1430% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00135 | 99.8% | 0.1352% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1280% | 0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00132 | 87.7% | -0.1162% | -0.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00157 | 73.9% | 0.1159% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.26 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **87,845**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
