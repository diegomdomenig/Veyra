# r2_fq46_intangible_adj_bp__int

The correction alone: ind((R&D capital + 0.3 x SG&A capital - goodwill) / market cap).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.01 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.90 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.54 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.54 |
| residual Sharpe after momentum and reversal | 1.01 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.42 |
| rank IC x 100 | 0.12 | -0.14 |
| IC t-stat | 1.39 | -1.27 |
| P&L t-stat, gross, unsmoothed | 2.79 | 1.80 |
| Sharpe, gross, best-net half-life | 0.95 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.32 |
| best-net half-life | 60 | 2 |
| style R² | 0.43 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **1.01** | 0.17 | -0.07 | 0.22 |
| unsmoothed (h0) | 0.88 | 0.99 | 0.18 | -0.10 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.13 | 0.27 | 0.02 | -0.00 | 0.05 | 0.38 | 0.15 | 0.30 | 0.00 | -0.29 | -0.41 | -0.42 | -0.44 | 0.25 | 0.43 | 1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.88 | 1.07% | 0.33% | 2.6% |
| 2 | 0.60 | 0.88 | 1.12% | 0.26% | 2.1% |
| 5 | 0.61 | 0.88 | 1.12% | 0.25% | 2.0% |
| 10 | 0.61 | 0.88 | 1.12% | 0.24% | 1.9% |
| 20 | 0.63 | 0.90 | 1.13% | 0.24% | 1.9% |
| 40 | 0.66 | 0.93 | 1.16% | 0.24% | 1.9% |
| 60 | 0.67 | 0.95 | 1.16% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.48 | -0.91 | -0.52 | -1.02 | -0.48 | -0.91 |
| 2013 | -0.15 | 1.30 | 0.86 | 1.09 | 0.57 | 1.30 | 0.86 |
| 2014 | 0.15 | 1.15 | 0.76 | 1.32 | 0.88 | 1.15 | 0.76 |
| 2015 | 0.06 | 1.07 | 0.74 | 1.21 | 0.84 | 1.07 | 0.74 |
| 2016 | -0.19 | -0.53 | -0.83 | -0.51 | -0.84 | -0.53 | -0.83 |
| 2017 | 0.14 | 1.07 | 0.75 | 1.11 | 0.74 | 1.07 | 0.75 |
| 2018 | 1.03 | 3.49 | 3.19 | 3.65 | 3.29 | 3.49 | 3.19 |
| 2019 | -0.42 | -0.65 | -0.96 | -0.90 | -1.25 | -0.65 | -0.96 |
| 2020 | 0.34 | 1.53 | 1.35 | 1.33 | 1.13 | 1.53 | 1.35 |
| 2021 | 0.47 | 1.33 | 1.05 | 1.06 | 0.75 | 1.33 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.52% against 1.65%).
- Against the market: long side 1.47% a year (Sharpe 1.55), short side 0.18% (Sharpe 0.14; positive = its names lagged the market); long share 89%. Raw: long 9.34%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.62% | 0.66 | 0.35 |
| mid | 16% | 0.27% | 0.30 | 0.33 |
| high | 46% | 0.76% | 1.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.049% | 3.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.048% | -2.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.045% | -2.7% | 1471 |
| AVII@2004-01-02 | SRPT | 0.041% | 2.5% | 2328 |
| HCA@2011-03-10 | HCA | 0.037% | 2.2% | 2476 |
| TSLA@2010-06-29 | TSLA | 0.036% | 2.2% | 2517 |
| MU@2004-01-02 | MU | 0.035% | 2.1% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.035% | 2.1% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.034% | -2.1% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.034% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 230.9% | 0.2289% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1589% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1541% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00130 | 114.4% | -0.1481% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1367% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00078 | 172.2% | 0.1337% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00064 | 199.7% | 0.1283% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1236% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1209% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00121 | 95.2% | -0.1155% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.49% against 1.65%).
- Against the market: long side 1.64% a year (Sharpe 1.67), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 100%. Raw: long 9.52%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.65% | 0.65 | 0.35 |
| mid | 15% | 0.25% | 0.26 | 0.33 |
| high | 45% | 0.75% | 1.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.050% | 3.0% | 2517 |
| AVII@2004-01-02 | SRPT | 0.049% | 3.0% | 2327 |
| SGMS@2004-01-02 | SGMS | -0.047% | -2.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.044% | -2.7% | 1471 |
| HCA@2011-03-10 | HCA | 0.037% | 2.2% | 2476 |
| HOME@2016-08-04 |  | 0.035% | 2.1% | 665 |
| TSLA@2010-06-29 | TSLA | 0.034% | 2.1% | 2517 |
| SZI@2004-05-12 | XPO | -0.033% | -2.0% | 2370 |
| EXAS@2004-01-02 | EXAS | 0.033% | 2.0% | 2516 |
| MED@2004-01-02 | MED | 0.032% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 230.9% | 0.2194% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1645% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1535% | 0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00125 | 114.4% | -0.1432% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1303% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1277% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00071 | 172.2% | 0.1217% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00069 | 170.8% | 0.1177% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1160% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1125% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.16 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **48,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
