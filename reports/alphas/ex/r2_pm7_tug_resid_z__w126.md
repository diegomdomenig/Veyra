# r2_pm7_tug_resid_z__w126

rk(Zi) - rk(Zo) over 6-1 months (catalogue b).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | -0.21 |
| residual Sharpe after momentum and reversal | 0.62 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.07 |
| rank IC x 100 | 0.11 | 0.21 |
| IC t-stat | 1.42 | 1.67 |
| P&L t-stat, gross, unsmoothed | 0.70 | -0.64 |
| Sharpe, gross, best-net half-life | 0.68 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.62** | 0.15 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.24 | 0.20 | 0.11 | -0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.10 | 0.02 | -0.04 | -0.20 | 0.40 | 0.08 | 0.05 | 0.18 | -0.13 | -0.14 | -0.03 | -0.07 | -0.01 | 0.27 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.24 | -1.30% | 1.43% | 11.4% |
| 2 | -0.29 | 0.30 | -0.47% | 0.70% | 5.6% |
| 5 | -0.12 | 0.36 | -0.19% | 0.52% | 4.1% |
| 10 | -0.02 | 0.40 | -0.03% | 0.43% | 3.4% |
| 20 | 0.08 | 0.47 | 0.13% | 0.36% | 2.9% |
| 40 | 0.23 | 0.59 | 0.36% | 0.32% | 2.6% |
| 60 | 0.33 | 0.68 | 0.53% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.13 | 0.14 | 0.15 | 0.15 | 0.16 | 0.17 | 0.16 | 0.16 | 0.15 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.47 | 1.12 | 0.40 | -0.80 | 1.47 | 1.12 |
| 2013 | 0.05 | 1.87 | 1.40 | 0.66 | -0.83 | 1.87 | 1.40 |
| 2014 | 0.14 | 1.68 | 1.18 | 1.45 | -0.01 | 1.68 | 1.18 |
| 2015 | 0.03 | 0.75 | 0.35 | 0.11 | -1.26 | 0.75 | 0.35 |
| 2016 | 0.27 | 1.99 | 1.63 | 1.96 | 0.88 | 1.99 | 1.63 |
| 2017 | -0.11 | 0.65 | 0.23 | 0.15 | -1.06 | 0.65 | 0.23 |
| 2018 | 1.11 | 2.95 | 2.63 | 3.07 | 2.02 | 2.95 | 2.63 |
| 2019 | 0.42 | -0.08 | -0.39 | 1.32 | 0.24 | -0.08 | -0.39 |
| 2020 | -0.28 | -0.99 | -1.27 | -1.65 | -2.35 | -0.99 | -1.27 |
| 2021 | -0.49 | -1.55 | -1.90 | -2.55 | -3.52 | -1.55 | -1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.04% against 1.09%).
- Against the market: long side 0.33% a year (Sharpe 0.37), short side 0.75% (Sharpe 0.86; positive = its names lagged the market); long share 30%. Raw: long 8.20%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.74% | 0.86 | 0.35 |
| mid | 48% | 0.52% | 0.60 | 0.33 |
| high | -16% | -0.17% | -0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.044% | 4.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.6% | 985 |
| MOXC@2016-11-15 | MOXC | -0.036% | -3.3% | 85 |
| W@2014-10-02 | W | 0.033% | 3.1% | 1574 |
| MRNA@2018-12-07 | MRNA | -0.033% | -3.0% | 525 |
| CPE@2004-01-02 | CPE | 0.032% | 2.9% | 1426 |
| UNFI@2004-01-02 | UNFI | 0.031% | 2.9% | 2517 |
| BCEI@2011-12-15 |  | -0.031% | -2.9% | 1590 |
| CVNA@2017-04-28 | CVNA | 0.030% | 2.8% | 903 |
| GME@2004-01-02 | GME | 0.029% | 2.6% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00179 | 146.0% | -0.2610% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00140 | 171.6% | -0.2406% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1678% | 1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00183 | 87.3% | -0.1599% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1384% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00143 | 91.1% | -0.1301% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00070 | 168.1% | -0.1177% | -1.1% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00302 | -35.6% | -0.1076% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00036 | 295.4% | 0.1057% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00098 | 103.9% | -0.1021% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.39% against 0.38%).
- Against the market: long side 0.08% a year (Sharpe 0.10), short side 0.28% (Sharpe 0.33; positive = its names lagged the market); long share 23%. Raw: long 7.95%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.19% | 0.22 | 0.35 |
| mid | 78% | 0.30% | 0.35 | 0.33 |
| high | -28% | -0.11% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.038% | 9.8% | 1951 |
| NVAX@2004-01-02 | NVAX | -0.029% | -7.6% | 985 |
| CREE@2004-01-02 | WOLF | 0.029% | 7.6% | 2517 |
| BE@2018-07-25 | BE | 0.028% | 7.4% | 547 |
| TGH@2007-10-10 | TGH | 0.028% | 7.2% | 2517 |
| CDIS@2004-01-02 | HLX | 0.025% | 6.6% | 1968 |
| SVU@2004-01-02 |  | 0.025% | 6.5% | 1220 |
| W@2014-10-02 | W | 0.025% | 6.5% | 1574 |
| EDIT@2016-02-03 | EDIT | -0.025% | -6.5% | 1219 |
| IPOA@2017-09-29 | SPCE | -0.025% | -6.4% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1871% | -4.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00126 | 146.0% | -0.1840% | -4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1708% | 4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1701% | 4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1210% | -3.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00055 | 199.7% | -0.1093% | -2.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00125 | 87.0% | 0.1087% | 2.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00146 | -74.4% | -0.1087% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00063 | 170.8% | -0.1078% | -2.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00094 | 109.7% | -0.1031% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **17,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
