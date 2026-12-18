# r2_ps31_ats_signed_move__w

Reversal tilted by trade size: -sum 2^-j z (1 - g/1.5) (small-trade moves faded twice as hard, large-trade moves not faded).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.66 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 19.4% |
| cost-model cost a year | 6.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 0.88% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.51 |
| residual Sharpe after momentum and reversal | 0.66 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.77 |
| rank IC x 100 | 0.07 | 0.16 |
| IC t-stat | 0.49 | 0.84 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.59 |
| Sharpe, gross, best-net half-life | 0.60 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.66 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.66** | -0.04 | 0.98 | 0.92 |
| unsmoothed (h0) | 0.77 | 0.23 | -0.00 | 0.72 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.02 | -0.11 | 0.07 | 0.25 | -0.43 | -0.57 | -0.14 | -0.31 | 0.21 | 0.32 | 0.22 | 0.23 | -0.08 | 0.66 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | 0.77 | -9.56% | 11.84% | 94.0% |
| 2 | -0.87 | 0.92 | -3.31% | 6.59% | 52.3% |
| 5 | -0.32 | 0.88 | -1.29% | 4.54% | 36.0% |
| 10 | -0.07 | 0.81 | -0.29% | 3.34% | 26.5% |
| 20 | -0.04 | 0.60 | -0.17% | 2.44% | 19.4% |
| 40 | -0.12 | 0.34 | -0.54% | 1.81% | 14.4% |
| 60 | -0.20 | 0.19 | -0.94% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | -0.19 | -0.09 | 0.02 | -0.06 | -0.11 | -0.22 | -0.03 | 0.17 | 0.12 | 0.02 | -0.16 | -0.08 | 0.03 | 0.06 | 0.08 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 2.90 | -1.02 | 3.63 | -4.03 | 2.50 | 1.47 |
| 2013 | 0.14 | 2.01 | -2.53 | 1.61 | -7.34 | 0.29 | -0.97 |
| 2014 | -0.25 | -0.18 | -2.91 | -1.08 | -6.93 | -0.60 | -1.41 |
| 2015 | 0.23 | 0.54 | -1.97 | 0.65 | -4.57 | -0.93 | -1.59 |
| 2016 | -0.38 | -0.10 | -2.84 | 0.36 | -4.86 | 1.25 | 0.31 |
| 2017 | 0.15 | 1.11 | -2.17 | 0.90 | -5.94 | 0.71 | -0.31 |
| 2018 | 0.46 | 1.67 | -1.53 | 2.07 | -3.92 | 0.02 | -0.94 |
| 2019 | -0.71 | -0.43 | -3.17 | -1.18 | -6.75 | 1.73 | 0.79 |
| 2020 | 0.73 | 2.12 | 1.35 | 1.96 | 0.36 | 1.02 | 0.72 |
| 2021 | -0.40 | 0.48 | -0.96 | -0.25 | -3.16 | 0.81 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 76% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.52% against 3.52%).
- Against the market: long side 2.02% a year (Sharpe 0.94), short side 1.51% (Sharpe 0.85; positive = its names lagged the market); long share 57%. Raw: long 9.89%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.79% | 0.57 | 0.34 |
| mid | 42% | 1.47% | 0.97 | 0.34 |
| high | 36% | 1.26% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.4% | 2281 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2053 |
| AMC@2013-12-18 | AMC | -0.030% | -0.8% | 1487 |
| SLCA@2012-02-01 | SLCA | 0.029% | 0.8% | 1736 |
| SGMS@2004-01-02 | SGMS | -0.028% | -0.8% | 2517 |
| CVI@2007-10-23 | CVI | -0.028% | -0.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.8% | 543 |
| GCO@2004-01-02 | GCO | 0.027% | 0.8% | 2517 |
| BZH@2004-01-02 | BZH | 0.027% | 0.8% | 2305 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.8% | 1696 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2158% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2046% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2021% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1847% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1686% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00110 | 140.1% | 0.1538% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1438% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1327% | 0.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00151 | 85.8% | -0.1297% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1260% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.52% against 2.53%).
- Against the market: long side 1.35% a year (Sharpe 0.73), short side 1.18% (Sharpe 0.75; positive = its names lagged the market); long share 53%. Raw: long 9.23%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.93% | 0.75 | 0.34 |
| mid | 36% | 0.90% | 0.64 | 0.34 |
| high | 28% | 0.70% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -3.1% | 2281 |
| SLCA@2012-02-01 | SLCA | 0.029% | 1.2% | 1736 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.1% | 1696 |
| WATT@2014-03-28 | WATT | 0.028% | 1.1% | 667 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.1% | 1949 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.0% | 2011 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.0% | 2390 |
| LCI@2004-01-02 | LCI | 0.026% | 1.0% | 1635 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |
| QSII@2004-01-02 | NXGN | 0.025% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2123% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2065% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1642% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1636% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1510% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00141 | 103.9% | -0.1469% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1413% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1411% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1319% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1186% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.05 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **27,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
