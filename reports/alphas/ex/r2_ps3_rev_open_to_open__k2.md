# r2_ps3_rev_open_to_open__k2

Minus the 2-day open-to-open residual move over sigma*sqrt(2) (plateau check).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.83 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.03 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 21.3% |
| cost-model cost a year | 7.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 0.95% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.29 |
| residual Sharpe after momentum and reversal | 0.83 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.76 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 0.90 | 0.76 |
| P&L t-stat, gross, unsmoothed | 2.08 | 0.98 |
| Sharpe, gross, best-net half-life | 0.62 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.83** | -0.05 | 0.95 | 0.89 |
| unsmoothed (h0) | 0.78 | 0.30 | -0.02 | 0.63 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.38 | 0.02 | -0.11 | 0.07 | 0.24 | -0.44 | -0.58 | -0.13 | -0.32 | 0.22 | 0.32 | 0.22 | 0.22 | -0.08 | 0.67 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.11 | 0.78 | -9.75% | 11.95% | 94.8% |
| 2 | -1.00 | 0.99 | -3.77% | 7.27% | 57.7% |
| 5 | -0.39 | 0.93 | -1.55% | 5.02% | 39.8% |
| 10 | -0.12 | 0.85 | -0.50% | 3.68% | 29.2% |
| 20 | -0.08 | 0.62 | -0.33% | 2.69% | 21.3% |
| 40 | -0.18 | 0.31 | -0.83% | 1.98% | 15.8% |
| 60 | -0.27 | 0.14 | -1.27% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.18 | 0.07 | -0.14 | -0.02 | -0.00 | -0.04 | -0.19 | -0.18 | 0.04 | 0.09 | 0.12 | 0.08 | -0.14 | -0.09 | -0.02 | 0.02 | 0.00 | 0.00 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.38 | -1.86 | 2.64 | -5.43 | 1.94 | 0.89 |
| 2013 | 0.03 | 1.88 | -3.09 | 0.97 | -8.06 | 0.31 | -1.06 |
| 2014 | 0.07 | 0.04 | -3.01 | -0.62 | -6.61 | -0.57 | -1.44 |
| 2015 | 0.44 | 0.71 | -2.13 | 0.64 | -4.89 | -0.87 | -1.61 |
| 2016 | -0.24 | 0.08 | -3.02 | 0.62 | -4.86 | 1.19 | 0.17 |
| 2017 | 0.16 | 1.15 | -2.44 | 1.04 | -5.95 | 0.72 | -0.38 |
| 2018 | 0.27 | 1.49 | -1.93 | 1.48 | -4.63 | 0.09 | -0.92 |
| 2019 | -0.50 | -0.13 | -3.11 | -0.76 | -6.43 | 1.80 | 0.79 |
| 2020 | 0.91 | 2.32 | 1.46 | 2.19 | 0.48 | 1.13 | 0.80 |
| 2021 | -0.35 | 0.45 | -1.12 | -0.34 | -3.43 | 0.83 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.76% against 3.75%).
- Against the market: long side 2.09% a year (Sharpe 1.02), short side 1.66% (Sharpe 0.90; positive = its names lagged the market); long share 56%. Raw: long 9.96%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.99% | 0.72 | 0.34 |
| mid | 40% | 1.52% | 1.00 | 0.34 |
| high | 33% | 1.24% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.1% | 2285 |
| AVII@2004-01-02 | SRPT | -0.034% | -0.9% | 2328 |
| SPPI@2004-01-02 | SPPI | 0.029% | 0.8% | 1592 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| CVI@2007-10-23 | CVI | -0.029% | -0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.028% | -0.7% | 1340 |
| GCO@2004-01-02 | GCO | 0.028% | 0.7% | 2517 |
| BZH@2004-01-02 | BZH | 0.028% | 0.7% | 2307 |
| CHRS@2014-11-06 | CHRS | 0.027% | 0.7% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.7% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2521% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2288% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2082% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00218 | 95.2% | -0.2076% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2046% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1765% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1718% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1648% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1634% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00126 | 119.6% | 0.1509% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.42% against 2.44%).
- Against the market: long side 1.15% a year (Sharpe 0.69), short side 1.29% (Sharpe 0.83; positive = its names lagged the market); long share 47%. Raw: long 9.04%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.98% | 0.82 | 0.34 |
| mid | 35% | 0.85% | 0.63 | 0.34 |
| high | 25% | 0.62% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -2.6% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.032% | 1.3% | 1951 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.3% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.2% | 1742 |
| LCI@2004-01-02 | LCI | 0.026% | 1.1% | 1639 |
| CSTM@2013-05-23 | CSTM | 0.025% | 1.0% | 1702 |
| ZAGG@2009-11-10 | ZAGG | 0.024% | 1.0% | 1087 |
| WATT@2014-03-28 | WATT | 0.023% | 0.9% | 669 |
| HYH@2014-11-03 | AVNS | 0.022% | 0.9% | 1552 |
| BZH@2004-01-02 | BZH | 0.021% | 0.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2453% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1930% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00137 | 134.8% | -0.1842% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00155 | 103.9% | -0.1613% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1594% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1579% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00160 | 95.2% | -0.1526% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1433% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1325% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1168% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.10 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **6,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
