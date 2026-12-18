# r2_pm7_tug_resid_z__w189

rk(Zi) - rk(Zo) over 9-1 months.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.85% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | -0.14 |
| residual Sharpe after momentum and reversal | 0.71 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.17 |
| rank IC x 100 | 0.20 | 0.30 |
| IC t-stat | 2.46 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.44 | -0.40 |
| Sharpe, gross, best-net half-life | 0.77 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.71** | 0.15 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.49 | 0.43 | 0.14 | -0.03 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.14 | 0.02 | -0.03 | -0.25 | 0.42 | 0.08 | 0.07 | 0.18 | -0.11 | -0.13 | 0.00 | -0.06 | -0.04 | 0.32 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.49 | -0.58% | 1.12% | 8.9% |
| 2 | 0.01 | 0.53 | 0.02% | 0.57% | 4.5% |
| 5 | 0.12 | 0.55 | 0.18% | 0.43% | 3.4% |
| 10 | 0.16 | 0.55 | 0.26% | 0.36% | 2.9% |
| 20 | 0.23 | 0.59 | 0.36% | 0.32% | 2.5% |
| 40 | 0.35 | 0.69 | 0.55% | 0.29% | 2.3% |
| 60 | 0.43 | 0.77 | 0.69% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.22 | 0.22 | 0.23 | 0.23 | 0.24 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.83 | 1.50 | 0.93 | 0.03 | 1.83 | 1.50 |
| 2013 | 0.23 | 1.91 | 1.48 | 1.36 | 0.19 | 1.91 | 1.48 |
| 2014 | 0.18 | 1.11 | 0.66 | 1.57 | 0.28 | 1.11 | 0.66 |
| 2015 | 0.15 | 0.80 | 0.40 | 0.69 | -0.37 | 0.80 | 0.40 |
| 2016 | 0.18 | 2.14 | 1.79 | 1.63 | 0.77 | 2.14 | 1.79 |
| 2017 | -0.24 | 0.95 | 0.55 | 0.31 | -0.72 | 0.95 | 0.55 |
| 2018 | 1.23 | 2.94 | 2.62 | 2.83 | 2.02 | 2.94 | 2.62 |
| 2019 | 0.38 | -0.53 | -0.83 | 0.67 | -0.19 | -0.53 | -0.83 |
| 2020 | -0.01 | -0.67 | -0.96 | -1.27 | -1.85 | -0.67 | -0.96 |
| 2021 | -0.28 | -0.94 | -1.23 | -1.65 | -2.56 | -0.94 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.19% against 1.22%).
- Against the market: long side 0.36% a year (Sharpe 0.40), short side 0.85% (Sharpe 0.98; positive = its names lagged the market); long share 30%. Raw: long 8.23%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.87% | 1.01 | 0.35 |
| mid | 41% | 0.50% | 0.60 | 0.33 |
| high | -13% | -0.15% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.047% | -3.9% | 525 |
| TGH@2007-10-10 | TGH | 0.043% | 3.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -2.9% | 985 |
| MOXC@2016-11-15 | MOXC | -0.035% | -2.9% | 85 |
| W@2014-10-02 | W | 0.034% | 2.8% | 1574 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.7% | 903 |
| UNFI@2004-01-02 | UNFI | 0.032% | 2.6% | 2517 |
| MU@2004-01-02 | MU | -0.030% | -2.4% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.028% | 2.3% | 1279 |
| NVR@2004-01-02 | NVR | 0.027% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2529% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00167 | 146.0% | -0.2434% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00056 | 281.1% | 0.1581% | 1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00137 | 91.1% | -0.1251% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00168 | 74.3% | -0.1247% | -1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00126 | 87.3% | -0.1101% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00101 | 103.9% | -0.1049% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00061 | 168.1% | -0.1020% | -0.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00108 | -91.8% | -0.0995% | -0.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00073 | 130.0% | 0.0950% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.74% against 0.78%).
- Against the market: long side 0.26% a year (Sharpe 0.31), short side 0.50% (Sharpe 0.58; positive = its names lagged the market); long share 35%. Raw: long 8.14%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.49% | 0.56 | 0.35 |
| mid | 71% | 0.55% | 0.65 | 0.33 |
| high | -33% | -0.26% | -0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.035% | 4.5% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.035% | -4.4% | 525 |
| MNTA@2004-06-22 |  | 0.032% | 4.1% | 2224 |
| CVNA@2017-04-28 | CVNA | 0.031% | 3.9% | 903 |
| NVAX@2004-01-02 | NVAX | -0.030% | -3.9% | 985 |
| W@2014-10-02 | W | 0.030% | 3.9% | 1574 |
| RUBI@2014-04-02 | MGNI | -0.029% | -3.7% | 944 |
| TDSC@2004-01-02 | DDD | -0.028% | -3.6% | 2434 |
| UNFI@2004-01-02 | UNFI | 0.027% | 3.4% | 2517 |
| BE@2018-07-25 | BE | 0.027% | 3.4% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2145% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00136 | 146.0% | -0.1986% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00043 | 295.4% | 0.1284% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1250% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00135 | -89.9% | 0.1213% | 1.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1171% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00092 | 121.7% | -0.1119% | -1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00123 | 91.1% | -0.1118% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00065 | 168.1% | -0.1096% | -1.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00136 | -74.4% | -0.1010% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.24 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **18,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
