# r2_ps33_clv_resid__k1

Minus the residual close location u of t-1 alone (close panel).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.10 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.25 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -2.20 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 15.1% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.47 |
| residual Sharpe after momentum and reversal | 0.97 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.64 |
| rank IC x 100 | -0.10 | -0.19 |
| IC t-stat | -1.56 | -2.31 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.42 |
| Sharpe, gross, best-net half-life | 0.37 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.97** | -0.08 | 0.13 | 0.21 |
| unsmoothed (h0) | 0.79 | 0.64 | -0.02 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | -0.04 | -0.06 | -0.01 | 0.15 | -0.64 | -0.06 | -0.38 | -0.19 | 0.30 | 0.30 | 0.17 | 0.24 | -0.24 | 0.54 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.13 | 0.79 | -16.03% | 16.75% | 132.9% |
| 2 | -6.25 | 1.05 | -8.34% | 9.49% | 75.4% |
| 5 | -3.51 | 0.94 | -5.13% | 6.27% | 49.7% |
| 10 | -2.06 | 0.81 | -3.37% | 4.45% | 35.3% |
| 20 | -1.20 | 0.60 | -2.27% | 3.15% | 25.0% |
| 40 | -0.68 | 0.45 | -1.52% | 2.26% | 18.0% |
| 60 | -0.52 | 0.37 | -1.25% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.07 | -0.09 | -0.19 | -0.18 | -0.10 | -0.01 | -0.09 | -0.15 | -0.09 | 0.00 | -0.09 | -0.12 | -0.06 | 0.02 | -0.01 | -0.06 | -0.11 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.73 | -4.98 | 3.73 | -12.06 | 1.25 | 0.44 |
| 2013 | -0.24 | 2.41 | -7.96 | 0.85 | -19.21 | 2.04 | 0.71 |
| 2014 | 0.29 | 2.65 | -7.07 | 3.26 | -13.75 | 0.79 | -0.60 |
| 2015 | 0.07 | 0.55 | -6.80 | 0.51 | -15.74 | -0.97 | -1.81 |
| 2016 | -0.39 | -0.24 | -8.49 | 0.43 | -14.60 | 1.18 | 0.05 |
| 2017 | -0.10 | -0.04 | -9.16 | 0.39 | -17.01 | 0.37 | -0.84 |
| 2018 | -0.06 | 0.37 | -8.36 | 0.05 | -16.89 | -0.82 | -1.87 |
| 2019 | -0.17 | 0.89 | -7.73 | -1.01 | -16.68 | 0.90 | -0.10 |
| 2020 | -0.28 | 0.76 | -3.68 | 0.40 | -8.36 | -0.46 | -1.04 |
| 2021 | -0.30 | 1.41 | -4.75 | 0.39 | -10.15 | 0.81 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 113% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.42% against 1.41%).
- Against the market: long side 0.68% a year (Sharpe 0.90), short side 0.73% (Sharpe 0.90; positive = its names lagged the market); long share 48%. Raw: long 8.55%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.20% | 0.25 | 0.34 |
| mid | 24% | 0.34% | 0.42 | 0.34 |
| high | 61% | 0.87% | 1.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.051% | -3.6% | 2328 |
| GME@2004-01-02 | GME | 0.047% | 3.4% | 2285 |
| REGI@2012-01-19 | REGI | -0.032% | -2.2% | 2098 |
| AMC@2013-12-18 | AMC | 0.029% | 2.0% | 1491 |
| STRP@2013-08-01 |  | -0.028% | -2.0% | 565 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.8% | 2331 |
| FTK@2005-07-27 | FTK | -0.026% | -1.8% | 1447 |
| CSTM@2013-05-23 | CSTM | 0.025% | 1.8% | 1702 |
| NABI@2004-01-02 | VXRT | 0.025% | 1.8% | 316 |
| ERI@2014-09-22 | CZR | 0.024% | 1.7% | 1177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00215 | 199.7% | -0.4290% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00142 | 151.2% | -0.2141% | -1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00183 | 92.7% | 0.1701% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1204% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1173% | -0.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00169 | 69.1% | -0.1171% | -0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00113 | 101.1% | -0.1143% | -0.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00242 | 46.8% | 0.1132% | 0.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00169 | 61.9% | 0.1043% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00070 | 146.0% | 0.1027% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 0.99% against 0.97%).
- Against the market: long side 0.35% a year (Sharpe 0.50), short side 0.62% (Sharpe 0.83; positive = its names lagged the market); long share 36%. Raw: long 8.23%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.08% | 0.11 | 0.34 |
| mid | 49% | 0.47% | 0.63 | 0.34 |
| high | 43% | 0.42% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.028% | 2.9% | 2517 |
| CREE@2004-01-02 | WOLF | -0.027% | -2.8% | 2517 |
| CPS@2013-10-17 | CPS | 0.027% | 2.8% | 1428 |
| DCPH@2017-09-28 | DCPH | -0.027% | -2.8% | 756 |
| CSTM@2013-05-23 | CSTM | 0.026% | 2.7% | 1702 |
| AKN@2004-11-24 | AKRX | 0.026% | 2.7% | 1761 |
| ICPT@2012-10-11 | ICPT | 0.024% | 2.5% | 2013 |
| TSRO@2012-06-28 |  | 0.024% | 2.5% | 1400 |
| IHP@2004-01-02 | DIN | -0.024% | -2.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.024% | 2.4% | 1825 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00083 | 281.1% | 0.2326% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2037% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1613% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1612% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00166 | 95.2% | -0.1581% | -1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00131 | 120.1% | -0.1572% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1534% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00125 | 99.8% | 0.1248% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00131 | 92.7% | 0.1216% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1180% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.15 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **79,627**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
