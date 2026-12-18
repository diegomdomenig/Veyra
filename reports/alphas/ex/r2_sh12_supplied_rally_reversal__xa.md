# r2_sh12_supplied_rally_reversal__xa

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3, the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on A, up, RR_5 / sigma and RR_21 / sigma.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 399% / 15% / 34% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.41 |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -3.05 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 9.5% |
| cost-model cost a year | 3.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.23 |
| residual Sharpe after momentum and reversal | 0.24 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.09 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.79 | -1.36 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.72 |
| Sharpe, gross, best-net half-life | -0.40 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.46 | -1.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.24** | -0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.24 | -0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.07 | 0.08 | -0.03 | 0.04 | 0.14 | -0.32 | 0.01 | -0.33 | -0.06 | 0.16 | 0.19 | 0.10 | 0.18 | -0.09 | 0.22 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.41 | 0.19 | -12.28% | 12.25% | 97.2% |
| 2 | -5.89 | -0.13 | -6.69% | 6.29% | 49.9% |
| 5 | -4.03 | -0.27 | -4.55% | 3.99% | 31.7% |
| 10 | -2.94 | -0.29 | -3.38% | 2.79% | 22.1% |
| 20 | -2.19 | -0.34 | -2.63% | 1.97% | 15.6% |
| 40 | -1.65 | -0.36 | -2.13% | 1.42% | 11.2% |
| 60 | -1.46 | -0.40 | -1.99% | 1.19% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.01 | 0.01 | -0.05 | -0.03 | -0.00 | 0.01 | 0.01 | -0.09 | -0.07 | -0.05 | 0.08 | 0.06 | 0.04 | 0.06 | 0.12 | 0.11 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -2.25 | -14.41 | -2.25 | -14.41 | -0.70 | -1.93 |
| 2013 | -0.13 | -0.65 | -13.57 | -0.65 | -13.57 | -0.18 | -1.48 |
| 2014 | -0.23 | -0.44 | -13.80 | -0.44 | -13.80 | -1.28 | -2.52 |
| 2015 | -0.17 | 1.07 | -10.04 | 1.07 | -10.04 | -1.36 | -2.37 |
| 2016 | 0.25 | 1.20 | -9.99 | 1.20 | -9.99 | 0.70 | -0.50 |
| 2017 | -0.19 | 0.20 | -11.92 | 0.20 | -11.92 | -1.35 | -2.57 |
| 2018 | 0.23 | 0.71 | -10.29 | 0.71 | -10.29 | -0.58 | -1.73 |
| 2019 | -0.17 | -1.12 | -11.98 | -1.12 | -11.98 | -1.15 | -2.18 |
| 2020 | 0.13 | 1.49 | -5.76 | 1.49 | -5.76 | 0.80 | -0.05 |
| 2021 | 0.19 | 0.55 | -8.46 | 0.55 | -8.46 | 0.27 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 399% of the gross P&L (15% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.06% against 0.22%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 0.26% (Sharpe 0.24; positive = its names lagged the market); long share -12%. Raw: long 7.85%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | 0.24% | 0.30 | 0.33 |
| mid | 93% | 0.21% | 0.27 | 0.34 |
| high | -102% | -0.23% | -0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.046% | 20.8% | 2243 |
| CLVS@2011-11-16 | CLVS | -0.039% | -17.8% | 1850 |
| LEAP@2005-06-29 |  | 0.037% | 16.7% | 554 |
| HRTX@2014-01-23 | HRTX | 0.035% | 15.8% | 1595 |
| AMC@2013-12-18 | AMC | -0.029% | -13.3% | 1449 |
| RVNC@2014-02-06 | RVNC | 0.028% | 12.8% | 1489 |
| MAT@2004-01-02 | MAT | -0.028% | -12.7% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.028% | -12.6% | 1450 |
| VIR@2019-10-11 | VIR | 0.027% | 12.4% | 294 |
| EGHT@2004-01-02 | EGHT | 0.027% | 12.3% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00168 | 134.8% | 0.2269% | 10.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00232 | 85.3% | 0.1981% | 9.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00192 | 95.2% | -0.1828% | -8.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00211 | 83.9% | 0.1769% | 8.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00208 | 81.1% | 0.1683% | 7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00109 | 151.2% | 0.1655% | 7.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00140 | 112.4% | 0.1571% | 7.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1481% | 6.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00226 | 62.9% | 0.1420% | 6.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1420% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.01 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **34,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
