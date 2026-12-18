# r2_fc1_growth_accel_sur__op_mcap

Operating-income acceleration in dollars over the previous close's market cap; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.06 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.01 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1055% / 13% / 327% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.18 | -0.01 |
| residual Sharpe after momentum and reversal | -0.06 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.23 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 1.84 | 2.09 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.04 |
| Sharpe, gross, best-net half-life | 0.05 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **-0.06** | 0.12 | -0.01 | 0.11 |
| unsmoothed (h0) | -0.18 | -0.27 | 0.08 | -0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.04 | 0.00 | 0.02 | -0.11 | 0.27 | -0.02 | -0.02 | 0.16 | -0.12 | -0.09 | -0.12 | 0.01 | 0.05 | 0.15 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.18 | -1.61% | 1.09% | 8.7% |
| 2 | -0.76 | -0.04 | -1.14% | 0.83% | 6.6% |
| 5 | -0.67 | -0.04 | -1.02% | 0.72% | 5.7% |
| 10 | -0.46 | 0.05 | -0.74% | 0.57% | 4.5% |
| 20 | -0.50 | -0.05 | -0.85% | 0.52% | 4.1% |
| 40 | -0.55 | -0.15 | -1.01% | 0.48% | 3.8% |
| 60 | -0.58 | -0.22 | -1.13% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.12 | 0.14 | 0.15 | 0.15 | 0.17 | 0.21 | 0.21 | 0.20 | 0.21 | 0.21 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.34 | -0.27 | -0.33 | -1.30 | 0.34 | -0.27 |
| 2013 | 0.27 | -0.89 | -1.62 | -0.90 | -2.14 | -0.89 | -1.62 |
| 2014 | -0.06 | -0.19 | -0.86 | -1.04 | -2.09 | -0.19 | -0.86 |
| 2015 | 0.72 | 0.51 | -0.06 | 1.82 | 0.83 | 0.51 | -0.06 |
| 2016 | -0.03 | -1.43 | -2.03 | -2.30 | -3.26 | -1.43 | -2.03 |
| 2017 | 0.36 | 0.43 | -0.17 | 1.01 | -0.12 | 0.43 | -0.17 |
| 2018 | -0.03 | 0.16 | -0.46 | -0.71 | -1.84 | 0.16 | -0.46 |
| 2019 | -0.08 | 0.88 | 0.36 | 0.43 | -0.52 | 0.88 | 0.36 |
| 2020 | -0.03 | -0.50 | -0.83 | -0.18 | -0.77 | -0.50 | -0.83 |
| 2021 | 0.12 | 1.04 | 0.63 | 0.12 | -0.64 | 1.04 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: -1055% of the gross P&L (13% of the absolute contributions); top 10 names: 327%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.09%).
- Against the market: long side 0.50% a year (Sharpe 0.36), short side -0.42% (Sharpe -0.28; positive = its names lagged the market); long share 627%. Raw: long 8.37%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 0.26% | 0.26 | 0.37 |
| mid | -223% | -0.19% | -0.21 | 0.33 |
| high | 29% | 0.03% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALDR@2014-05-08 |  | 0.051% | 58.0% | 1093 |
| GDP@2004-01-02 | GDP | 0.050% | 57.1% | 755 |
| FSLR@2006-11-17 | FSLR | 0.050% | 57.1% | 2515 |
| ENDP@2004-01-02 | ENDP | -0.049% | -56.0% | 1824 |
| CWEI@2004-01-02 |  | 0.049% | 56.0% | 1321 |
| MU@2004-01-02 | MU | 0.045% | 51.9% | 2514 |
| LINTA@2006-05-10 | QRTEA | 0.044% | 50.8% | 1398 |
| CWH@2016-10-07 | CWH | 0.044% | 50.3% | 1061 |
| PAMT@2012-03-22 | HEAR | 0.043% | 49.0% | 868 |
| MSTR@2004-01-02 | MSTR | -0.041% | -47.4% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2888% | 33.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2554% | 29.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00126 | 172.2% | 0.2177% | 24.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2139% | -24.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00159 | 124.5% | 0.1975% | 22.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00129 | 151.2% | -0.1949% | -22.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00200 | 92.5% | 0.1851% | 21.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1850% | 21.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00138 | 130.4% | 0.1806% | 20.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1711% | -19.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 380% of the gross P&L (12% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.37% against -0.27%).
- Against the market: long side 0.57% a year (Sharpe 0.41), short side -0.84% (Sharpe -0.57; positive = its names lagged the market); long share -210%. Raw: long 8.46%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.07% | 0.07 | 0.36 |
| mid | 58% | -0.16% | -0.18 | 0.33 |
| high | 68% | -0.18% | -0.25 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | -18.5% | 1569 |
| NVAX@2004-01-02 | NVAX | -0.049% | 18.1% | 878 |
| KMRT@2004-01-02 | SHLD | 0.047% | -17.4% | 1334 |
| VSTO@2015-02-10 | VSTO | -0.046% | 17.0% | 1183 |
| ESPR@2013-06-26 | ESPR | -0.045% | 16.7% | 1598 |
| MRO@2004-01-02 | MRO | 0.044% | -16.2% | 2237 |
| ENDP@2004-01-02 | ENDP | -0.043% | 15.8% | 1610 |
| ALDR@2014-05-08 |  | 0.042% | -15.4% | 984 |
| GDP@2004-01-02 | GDP | 0.042% | -15.4% | 693 |
| FSLR@2006-11-17 | FSLR | 0.041% | -15.4% | 2270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00256 | 130.4% | 0.3334% | -12.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00179 | 146.0% | 0.2615% | -9.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 230.9% | 0.2560% | -9.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00119 | 199.7% | 0.2370% | -8.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2316% | 8.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2219% | -8.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00119 | 172.2% | 0.2041% | -7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2009% | 7.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00188 | 95.2% | 0.1790% | -6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1781% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.06 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **56,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
