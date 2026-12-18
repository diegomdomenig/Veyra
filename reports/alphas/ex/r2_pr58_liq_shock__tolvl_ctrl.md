# r2_pr58_liq_shock__tolvl_ctrl

Control: minus ln mean turnover over 252 sessions (turnover level).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | -0.03 |
| residual Sharpe after momentum and reversal | 0.41 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.08 |
| rank IC x 100 | 0.12 | 0.55 |
| IC t-stat | 0.90 | 2.48 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.08 |
| Sharpe, gross, best-net half-life | 0.22 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.41** | -0.08 | -0.10 | 0.05 |
| unsmoothed (h0) | 0.12 | 0.27 | -0.10 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | -0.23 | -0.22 | 0.27 | -0.80 | -0.13 | 0.13 | -0.10 | 0.10 | 0.19 | 0.10 | 0.13 | 0.04 | -0.24 | 0.74 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.12 | -0.40% | 0.45% | 3.6% |
| 2 | -0.12 | 0.12 | -0.29% | 0.33% | 2.6% |
| 5 | -0.10 | 0.12 | -0.25% | 0.30% | 2.4% |
| 10 | -0.09 | 0.13 | -0.22% | 0.29% | 2.3% |
| 20 | -0.08 | 0.15 | -0.18% | 0.28% | 2.2% |
| 40 | -0.05 | 0.19 | -0.11% | 0.28% | 2.2% |
| 60 | -0.02 | 0.22 | -0.04% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.16 | 0.16 | 0.15 | 0.16 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.46 | 0.20 | 0.33 | 0.00 | 0.46 | 0.20 |
| 2013 | 0.15 | -0.23 | -0.51 | -0.21 | -0.56 | -0.23 | -0.51 |
| 2014 | -0.19 | 0.56 | 0.30 | 0.51 | 0.16 | 0.56 | 0.30 |
| 2015 | 0.46 | 1.35 | 1.05 | 1.20 | 0.86 | 1.35 | 1.05 |
| 2016 | 0.58 | 1.91 | 1.62 | 2.16 | 1.82 | 1.91 | 1.62 |
| 2017 | -0.37 | -0.26 | -0.55 | -0.25 | -0.59 | -0.26 | -0.55 |
| 2018 | 0.15 | 0.70 | 0.43 | 0.54 | 0.21 | 0.70 | 0.43 |
| 2019 | 0.39 | 1.23 | 0.90 | 1.30 | 0.90 | 1.23 | 0.90 |
| 2020 | -0.85 | -1.52 | -1.67 | -1.85 | -2.03 | -1.52 | -1.67 |
| 2021 | 0.52 | 0.53 | 0.30 | 0.30 | 0.06 | 0.53 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: 141% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.40% against 0.49%).
- Against the market: long side 0.59% a year (Sharpe 0.43), short side -0.14% (Sharpe -0.13; positive = its names lagged the market); long share 132%. Raw: long 8.47%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 751% | 3.68% | 0.83 | 0.36 |
| mid | -299% | -1.46% | -0.69 | 0.31 |
| high | -353% | -1.73% | -0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.052% | 10.5% | 2307 |
| GME@2004-01-02 | GME | 0.051% | 10.5% | 2285 |
| EDMC@2009-10-02 | EDMC | -0.049% | -10.0% | 147 |
| ICPT@2012-10-11 | ICPT | 0.046% | 9.5% | 2014 |
| NVDA@2004-01-02 | NVDA | -0.044% | -8.9% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.043% | 8.8% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.040% | -8.2% | 2504 |
| TTWO@2004-01-02 | TTWO | -0.039% | -8.0% | 2517 |
| UAG@2004-01-02 | PAG | 0.037% | 7.5% | 2517 |
| PPC@2009-12-29 | PPC | 0.036% | 7.4% | 2422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00127 | 281.1% | 0.3573% | 7.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2960% | 6.1% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00246 | 68.7% | 0.1690% | 3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1546% | -3.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00173 | 86.9% | 0.1503% | 3.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00179 | 81.1% | 0.1447% | 3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1393% | 2.8% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00187 | -73.9% | -0.1385% | -2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1254% | -2.6% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00190 | 60.6% | 0.1152% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 93% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.31% against 0.30%).
- Against the market: long side 0.40% a year (Sharpe 0.27), short side -0.17% (Sharpe -0.14; positive = its names lagged the market); long share 174%. Raw: long 8.28%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1261% | 3.74% | 0.80 | 0.37 |
| mid | -508% | -1.51% | -0.71 | 0.31 |
| high | -653% | -1.94% | -0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.051% | 17.1% | 2307 |
| NVDA@2004-01-02 | NVDA | -0.048% | -16.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.046% | -15.5% | 2435 |
| EDMC@2009-10-02 | EDMC | -0.045% | -15.3% | 147 |
| GME@2004-01-02 | GME | 0.045% | 15.1% | 2285 |
| LOGI@2004-01-02 | LOGI | 0.042% | 14.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.042% | -14.1% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.040% | 13.6% | 2014 |
| DPZ@2004-07-13 | DPZ | -0.040% | -13.5% | 2504 |
| NFLX@2004-01-02 | NFLX | -0.037% | -12.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00108 | 281.1% | 0.3045% | 10.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2257% | 7.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1726% | -5.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00124 | 119.6% | 0.1488% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00110 | 121.7% | 0.1337% | 4.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00152 | 86.9% | 0.1316% | 4.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00157 | 81.1% | 0.1271% | 4.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00185 | 68.7% | 0.1269% | 4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1244% | -4.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00162 | -73.9% | -0.1198% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.30 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **36,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
