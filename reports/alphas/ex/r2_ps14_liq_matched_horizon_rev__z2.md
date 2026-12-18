# r2_ps14_liq_matched_horizon_rev__z2

Control: fixed -Z_2 to t-1 for every name.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 21.0% |
| cost-model cost a year | 6.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 0.85% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.45 |
| residual Sharpe after momentum and reversal | 0.60 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.77 |
| rank IC x 100 | 0.03 | 0.14 |
| IC t-stat | 0.23 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.36 |
| Sharpe, gross, best-net half-life | 0.59 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.66 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.60** | -0.05 | 0.96 | 0.90 |
| unsmoothed (h0) | 0.69 | 0.14 | -0.02 | 0.68 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.38 | 0.02 | -0.11 | 0.07 | 0.24 | -0.44 | -0.57 | -0.13 | -0.32 | 0.21 | 0.32 | 0.22 | 0.22 | -0.08 | 0.66 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 0.69 | -9.75% | 11.75% | 93.3% |
| 2 | -1.04 | 0.91 | -3.95% | 7.14% | 56.7% |
| 5 | -0.43 | 0.87 | -1.73% | 4.94% | 39.2% |
| 10 | -0.16 | 0.79 | -0.65% | 3.63% | 28.8% |
| 20 | -0.11 | 0.59 | -0.44% | 2.65% | 21.0% |
| 40 | -0.20 | 0.30 | -0.89% | 1.96% | 15.6% |
| 60 | -0.28 | 0.13 | -1.30% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.14 | 0.03 | -0.20 | -0.06 | 0.01 | -0.01 | -0.15 | -0.23 | -0.02 | 0.15 | 0.18 | -0.01 | -0.19 | -0.05 | 0.02 | 0.05 | 0.03 | 0.02 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.67 | -1.56 | 3.35 | -4.75 | 2.01 | 0.96 |
| 2013 | 0.03 | 2.02 | -2.91 | 1.28 | -7.45 | 0.39 | -0.98 |
| 2014 | -0.11 | -0.05 | -3.04 | -0.86 | -6.68 | -0.57 | -1.42 |
| 2015 | 0.16 | 0.55 | -2.24 | 0.37 | -4.93 | -0.90 | -1.62 |
| 2016 | -0.47 | -0.27 | -3.27 | 0.08 | -5.17 | 1.13 | 0.11 |
| 2017 | 0.05 | 1.00 | -2.52 | 0.75 | -6.04 | 0.70 | -0.41 |
| 2018 | 0.22 | 1.45 | -2.02 | 1.39 | -4.72 | 0.01 | -1.01 |
| 2019 | -0.61 | -0.25 | -3.23 | -0.94 | -6.37 | 1.92 | 0.91 |
| 2020 | 1.06 | 2.23 | 1.40 | 2.28 | 0.71 | 1.08 | 0.76 |
| 2021 | -0.59 | 0.27 | -1.28 | -0.74 | -3.68 | 0.62 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.49% against 3.44%).
- Against the market: long side 1.95% a year (Sharpe 0.94), short side 1.49% (Sharpe 0.81; positive = its names lagged the market); long share 57%. Raw: long 9.82%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.75% | 0.55 | 0.34 |
| mid | 42% | 1.43% | 0.94 | 0.34 |
| high | 37% | 1.26% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -1.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.033% | -1.0% | 1491 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2055 |
| AVII@2004-01-02 | SRPT | -0.032% | -0.9% | 2328 |
| SLCA@2012-02-01 | SLCA | 0.031% | 0.9% | 1740 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.8% | 545 |
| CVI@2007-10-23 | CVI | -0.029% | -0.8% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.8% | 1592 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.8% | 1491 |
| BZH@2004-01-02 | BZH | 0.026% | 0.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2260% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2252% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2240% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00112 | 199.7% | -0.2229% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00201 | 95.2% | -0.1910% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1679% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1654% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1610% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00120 | 119.6% | 0.1433% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1347% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.28% against 2.25%).
- Against the market: long side 1.05% a year (Sharpe 0.60), short side 1.21% (Sharpe 0.74; positive = its names lagged the market); long share 46%. Raw: long 8.93%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.85% | 0.71 | 0.34 |
| mid | 34% | 0.77% | 0.55 | 0.34 |
| high | 28% | 0.62% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -3.6% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.038% | 1.7% | 1951 |
| AVII@2004-01-02 | SRPT | -0.031% | -1.4% | 2327 |
| AMC@2013-12-18 | AMC | -0.029% | -1.3% | 1491 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.3% | 1740 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.2% | 1491 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.2% | 1702 |
| LCI@2004-01-02 | LCI | 0.025% | 1.1% | 1639 |
| CAKE@2004-01-02 | CAKE | 0.025% | 1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.025% | -1.1% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2540% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1836% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1686% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1626% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1597% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1522% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00149 | 95.2% | -0.1420% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00071 | 199.7% | -0.1412% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00123 | 103.9% | -0.1277% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1211% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **4,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
