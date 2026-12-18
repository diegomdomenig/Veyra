# r2_fc1_growth_accel_sur__op_mcap

Operating-income acceleration in dollars over the previous close's market cap; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.06 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.02 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1124% / 13% / 357% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.25 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.19 | -0.01 |
| residual Sharpe after momentum and reversal | -0.06 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.23 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 1.80 | 2.06 |
| P&L t-stat, gross, unsmoothed | -0.63 | -0.05 |
| Sharpe, gross, best-net half-life | 0.05 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **-0.06** | 0.12 | -0.01 | 0.11 |
| unsmoothed (h0) | -0.19 | -0.28 | 0.08 | -0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.04 | 0.00 | 0.02 | -0.11 | 0.27 | -0.02 | -0.02 | 0.16 | -0.11 | -0.09 | -0.12 | 0.01 | 0.05 | 0.15 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.19 | -1.62% | 1.09% | 8.7% |
| 2 | -0.76 | -0.05 | -1.15% | 0.83% | 6.6% |
| 5 | -0.68 | -0.05 | -1.03% | 0.72% | 5.7% |
| 10 | -0.46 | 0.05 | -0.74% | 0.57% | 4.5% |
| 20 | -0.51 | -0.05 | -0.86% | 0.52% | 4.1% |
| 40 | -0.55 | -0.15 | -1.00% | 0.48% | 3.8% |
| 60 | -0.57 | -0.21 | -1.12% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.12 | 0.14 | 0.15 | 0.15 | 0.17 | 0.20 | 0.21 | 0.20 | 0.21 | 0.21 | 0.19 | 0.19 | 0.20 | 0.19 | 0.21 | 0.20 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.29 | -0.32 | -0.36 | -1.33 | 0.29 | -0.32 |
| 2013 | 0.27 | -0.88 | -1.61 | -0.89 | -2.13 | -0.88 | -1.61 |
| 2014 | -0.06 | -0.20 | -0.87 | -1.05 | -2.10 | -0.20 | -0.87 |
| 2015 | 0.72 | 0.52 | -0.06 | 1.81 | 0.82 | 0.52 | -0.06 |
| 2016 | -0.03 | -1.43 | -2.03 | -2.33 | -3.30 | -1.43 | -2.03 |
| 2017 | 0.36 | 0.43 | -0.17 | 1.00 | -0.13 | 0.43 | -0.17 |
| 2018 | -0.03 | 0.14 | -0.48 | -0.71 | -1.83 | 0.14 | -0.48 |
| 2019 | -0.07 | 0.85 | 0.33 | 0.45 | -0.50 | 0.85 | 0.33 |
| 2020 | -0.04 | -0.49 | -0.82 | -0.19 | -0.78 | -0.49 | -0.82 |
| 2021 | 0.12 | 1.06 | 0.64 | 0.12 | -0.64 | 1.06 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: -1124% of the gross P&L (13% of the absolute contributions); top 10 names: 357%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against 0.08%).
- Against the market: long side 0.50% a year (Sharpe 0.36), short side -0.43% (Sharpe -0.28; positive = its names lagged the market); long share 682%. Raw: long 8.37%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 316% | 0.25% | 0.25 | 0.37 |
| mid | -244% | -0.20% | -0.21 | 0.33 |
| high | 27% | 0.02% | 0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALDR@2014-05-08 |  | 0.051% | 63.3% | 1093 |
| GDP@2004-01-02 | GDP | 0.050% | 62.7% | 755 |
| FSLR@2006-11-17 | FSLR | 0.050% | 62.4% | 2515 |
| ENDP@2004-01-02 | ENDP | -0.049% | -61.2% | 1824 |
| CWEI@2004-01-02 |  | 0.049% | 61.1% | 1321 |
| MU@2004-01-02 | MU | 0.045% | 56.8% | 2514 |
| LINTA@2006-05-10 | QRTEA | 0.044% | 55.4% | 1398 |
| CWH@2016-10-07 | CWH | 0.044% | 54.8% | 1061 |
| PAMT@2012-03-22 | HEAR | 0.043% | 53.6% | 868 |
| MSTR@2004-01-02 | MSTR | -0.041% | -51.8% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2886% | 36.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2565% | 32.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00126 | 172.2% | 0.2173% | 27.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2139% | -26.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00159 | 124.5% | 0.1974% | 24.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00129 | 151.2% | -0.1947% | -24.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1855% | 23.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00200 | 92.5% | 0.1850% | 23.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1807% | 22.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1715% | -21.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 360% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.37% against -0.28%).
- Against the market: long side 0.57% a year (Sharpe 0.41), short side -0.85% (Sharpe -0.58; positive = its names lagged the market); long share -202%. Raw: long 8.45%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | 0.07% | 0.07 | 0.36 |
| mid | 56% | -0.16% | -0.18 | 0.33 |
| high | 68% | -0.19% | -0.26 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | -17.9% | 1569 |
| NVAX@2004-01-02 | NVAX | -0.049% | 17.6% | 878 |
| KMRT@2004-01-02 | SHLD | 0.047% | -16.8% | 1334 |
| VSTO@2015-02-10 | VSTO | -0.046% | 16.5% | 1183 |
| ESPR@2013-06-26 | ESPR | -0.045% | 16.1% | 1598 |
| MRO@2004-01-02 | MRO | 0.044% | -15.6% | 2237 |
| ENDP@2004-01-02 | ENDP | -0.043% | 15.3% | 1610 |
| ALDR@2014-05-08 |  | 0.042% | -14.9% | 984 |
| GDP@2004-01-02 | GDP | 0.042% | -14.9% | 693 |
| FSLR@2006-11-17 | FSLR | 0.042% | -14.8% | 2270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00256 | 130.4% | 0.3334% | -11.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00179 | 146.0% | 0.2615% | -9.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 230.9% | 0.2559% | -9.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00119 | 199.7% | 0.2379% | -8.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2316% | 8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2220% | -7.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00118 | 172.2% | 0.2038% | -7.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2011% | 7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00188 | 95.2% | 0.1793% | -6.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1787% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.06 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **12,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
