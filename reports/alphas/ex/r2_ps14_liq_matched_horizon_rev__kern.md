# r2_ps14_liq_matched_horizon_rev__kern

Exponential reversal kernel with a per-stock half-life 5**slow sessions (1 to 5), truncated at 21 days, to t-1.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 15.4% |
| cost-model cost a year | 4.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 1.24% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.82 | 0.61 |
| residual Sharpe after momentum and reversal | 0.49 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.71 |
| rank IC x 100 | 0.07 | 0.16 |
| IC t-stat | 0.44 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.70 |
| Sharpe, gross, best-net half-life | 0.81 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.60 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.49** | -0.07 | 0.90 | 0.86 |
| unsmoothed (h0) | 0.82 | 0.27 | -0.02 | 0.88 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.03 | -0.12 | 0.07 | 0.26 | -0.30 | -0.61 | -0.07 | -0.29 | 0.17 | 0.28 | 0.19 | 0.20 | -0.04 | 0.60 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.82 | -5.63% | 8.30% | 65.9% |
| 2 | -0.28 | 0.87 | -1.01% | 3.93% | 31.2% |
| 5 | 0.05 | 0.86 | 0.17% | 2.63% | 20.9% |
| 10 | 0.19 | 0.81 | 0.70% | 1.94% | 15.4% |
| 20 | 0.15 | 0.60 | 0.57% | 1.43% | 11.4% |
| 40 | -0.00 | 0.33 | -0.01% | 1.08% | 8.6% |
| 60 | -0.11 | 0.18 | -0.45% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.05 | -0.13 | -0.05 | 0.03 | -0.02 | -0.03 | -0.08 | 0.05 | 0.16 | 0.10 | 0.01 | -0.12 | -0.05 | 0.00 | 0.01 | 0.01 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.80 | -0.63 | 2.84 | -2.28 | 1.90 | 0.89 |
| 2013 | 0.16 | 1.45 | -1.42 | 1.72 | -4.29 | 0.41 | -0.85 |
| 2014 | -0.23 | -0.11 | -1.84 | -0.94 | -4.77 | -0.36 | -1.17 |
| 2015 | -0.04 | -0.10 | -1.71 | 0.29 | -3.20 | -0.78 | -1.50 |
| 2016 | -0.31 | 0.09 | -1.68 | -0.09 | -3.74 | 1.37 | 0.49 |
| 2017 | 0.26 | 1.28 | -0.83 | 0.97 | -3.56 | 1.04 | 0.02 |
| 2018 | 0.30 | 1.27 | -0.80 | 1.73 | -2.33 | 0.31 | -0.62 |
| 2019 | -0.51 | 0.53 | -1.24 | -0.46 | -4.13 | 2.16 | 1.26 |
| 2020 | 0.82 | 1.91 | 1.41 | 2.16 | 1.12 | 1.24 | 0.96 |
| 2021 | -0.19 | 0.88 | -0.10 | 0.18 | -1.82 | 1.42 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.23% against 3.17%).
- Against the market: long side 1.72% a year (Sharpe 0.91), short side 1.45% (Sharpe 0.78; positive = its names lagged the market); long share 54%. Raw: long 9.59%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.53% | 0.42 | 0.34 |
| mid | 42% | 1.33% | 0.96 | 0.33 |
| high | 41% | 1.31% | 0.84 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.3% | 2285 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2055 |
| CWEI@2004-01-02 |  | -0.025% | -0.8% | 1340 |
| ICPT@2012-10-11 | ICPT | -0.024% | -0.8% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.023% | -0.7% | 2517 |
| WOR@2004-01-02 | WOR | -0.023% | -0.7% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.023% | -0.7% | 545 |
| OSTK@2004-01-02 | OSTK | -0.023% | -0.7% | 2181 |
| CVI@2007-10-23 | CVI | -0.023% | -0.7% | 2517 |
| PCG@2004-01-02 | PCG | 0.022% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2475% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1704% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1662% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00078 | 199.7% | -0.1566% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1262% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1245% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1233% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1154% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1147% | 0.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00151 | 71.6% | -0.1080% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.95% against 2.92%).
- Against the market: long side 1.48% a year (Sharpe 0.78), short side 1.44% (Sharpe 0.83; positive = its names lagged the market); long share 51%. Raw: long 9.36%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.76% | 0.61 | 0.34 |
| mid | 39% | 1.13% | 0.77 | 0.34 |
| high | 35% | 1.03% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.078% | -2.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.1% | 2013 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.0% | 2180 |
| GCO@2004-01-02 | GCO | 0.028% | 1.0% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.0% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1702 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| BWS@2004-01-02 | CAL | 0.027% | 0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2354% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1639% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1621% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1552% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1411% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1369% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1211% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00126 | 95.2% | -0.1197% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1193% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1110% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.03 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **5,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
