# r2_pm7_tug_resid_z__on_xmom

Overnight leg alone with the total-return 12-1 T-stat regressed out: overnight share at fixed total.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | -0.06 |
| residual Sharpe after momentum and reversal | 0.78 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.22 |
| rank IC x 100 | -0.03 | 0.14 |
| IC t-stat | -0.36 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.75 | -0.18 |
| Sharpe, gross, best-net half-life | 0.52 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.78** | -0.12 | -0.03 | 0.14 |
| unsmoothed (h0) | 0.25 | 0.52 | -0.16 | -0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | -0.29 | 0.02 | -0.00 | -0.26 | -0.35 | 0.12 | -0.30 | 0.08 | 0.19 | 0.20 | 0.24 | 0.20 | -0.31 | 0.30 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.25 | -0.66% | 0.80% | 6.4% |
| 2 | -0.17 | 0.28 | -0.27% | 0.45% | 3.6% |
| 5 | -0.08 | 0.31 | -0.13% | 0.36% | 2.9% |
| 10 | -0.02 | 0.35 | -0.03% | 0.32% | 2.5% |
| 20 | 0.04 | 0.40 | 0.07% | 0.29% | 2.3% |
| 40 | 0.13 | 0.48 | 0.20% | 0.27% | 2.2% |
| 60 | 0.18 | 0.52 | 0.28% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.01 | -0.01 | -0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.85 | 1.46 | 1.29 | 0.52 | 1.85 | 1.46 |
| 2013 | 0.01 | 1.49 | 1.04 | 0.85 | -0.03 | 1.49 | 1.04 |
| 2014 | -0.06 | 0.77 | 0.32 | 0.40 | -0.54 | 0.77 | 0.32 |
| 2015 | -0.53 | -0.94 | -1.21 | -0.71 | -1.26 | -0.94 | -1.21 |
| 2016 | 0.16 | 2.78 | 2.49 | 2.43 | 1.82 | 2.78 | 2.49 |
| 2017 | -0.39 | 0.23 | -0.16 | 0.32 | -0.51 | 0.23 | -0.16 |
| 2018 | 0.85 | 3.02 | 2.62 | 3.08 | 2.21 | 3.02 | 2.62 |
| 2019 | 0.31 | -0.27 | -0.69 | 0.85 | 0.06 | -0.27 | -0.69 |
| 2020 | -0.31 | -0.70 | -0.99 | -1.34 | -1.84 | -0.70 | -0.99 |
| 2021 | -0.50 | -1.35 | -1.69 | -2.13 | -2.81 | -1.35 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.76% against 0.79%).
- Against the market: long side 0.17% a year (Sharpe 0.20), short side 0.61% (Sharpe 0.76; positive = its names lagged the market); long share 22%. Raw: long 8.05%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 0.88% | 1.06 | 0.35 |
| mid | 6% | 0.05% | 0.06 | 0.33 |
| high | -16% | -0.13% | -0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.039% | -5.0% | 1590 |
| TGH@2007-10-10 | TGH | 0.038% | 4.8% | 2517 |
| W@2014-10-02 | W | 0.037% | 4.6% | 1574 |
| MRNA@2018-12-07 | MRNA | -0.035% | -4.4% | 525 |
| GME@2004-01-02 | GME | 0.034% | 4.3% | 2285 |
| MOXC@2016-11-15 | MOXC | -0.031% | -3.9% | 85 |
| UNFI@2004-01-02 | UNFI | 0.030% | 3.8% | 2517 |
| MU@2004-01-02 | MU | -0.029% | -3.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.028% | 3.6% | 903 |
| NVR@2004-01-02 | NVR | 0.027% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00141 | 171.6% | -0.2414% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00116 | 146.0% | -0.1694% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1345% | -1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00111 | 110.5% | 0.1232% | 1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00124 | 87.3% | -0.1083% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00064 | 168.1% | -0.1068% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00078 | 134.8% | 0.1047% | 1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00095 | 103.9% | -0.0987% | -1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00133 | 74.3% | -0.0987% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00099 | 96.0% | 0.0952% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 116% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.38% against 0.39%).
- Against the market: long side 0.10% a year (Sharpe 0.11), short side 0.27% (Sharpe 0.34; positive = its names lagged the market); long share 27%. Raw: long 7.98%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 0.70% | 0.82 | 0.35 |
| mid | 13% | 0.05% | 0.06 | 0.33 |
| high | -92% | -0.36% | -0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.040% | 10.1% | 2517 |
| BCEI@2011-12-15 |  | -0.033% | -8.3% | 1590 |
| MRNA@2018-12-07 | MRNA | -0.028% | -7.0% | 525 |
| W@2014-10-02 | W | 0.026% | 6.7% | 1574 |
| RUBI@2014-04-02 | MGNI | -0.025% | -6.4% | 944 |
| MOXC@2016-11-15 | MOXC | -0.025% | -6.4% | 85 |
| TXT@2004-01-02 | TXT | 0.025% | 6.3% | 2517 |
| MGG@2004-01-02 | MGM | -0.024% | -6.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.024% | -6.1% | 985 |
| DW@2004-01-02 | LCII | 0.024% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2118% | -5.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00066 | 199.7% | -0.1320% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1270% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1203% | 3.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1097% | 2.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00141 | 74.3% | -0.1048% | -2.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00094 | 110.5% | 0.1037% | 2.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00095 | 108.0% | -0.1030% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1029% | 2.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00165 | -61.9% | -0.1020% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.08 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **18,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
