# r2_sh12_supplied_rally_reversal

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3 sessions (the catalogue's construction, z transform).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 20% / -15% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.84 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.83 |
| residual Sharpe after momentum and reversal | 0.80 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.90 |
| rank IC x 100 | 0.15 | 0.12 |
| IC t-stat | 2.12 | 1.87 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.48 |
| Sharpe, gross, best-net half-life | -0.08 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.80** | -0.01 | 0.08 | 0.03 |
| unsmoothed (h0) | 0.91 | 0.80 | -0.01 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | -0.04 | -0.01 | 0.04 | 0.06 | -0.26 | -0.11 | -0.30 | 0.10 | 0.13 | 0.16 | 0.10 | 0.15 | -0.08 | 0.19 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.84 | 0.91 | -10.85% | 12.05% | 95.6% |
| 2 | -3.67 | 0.37 | -5.02% | 5.28% | 41.9% |
| 5 | -2.35 | 0.18 | -3.06% | 3.04% | 24.1% |
| 10 | -1.59 | 0.14 | -2.09% | 2.02% | 16.0% |
| 20 | -1.17 | 0.04 | -1.63% | 1.43% | 11.4% |
| 40 | -0.89 | -0.03 | -1.39% | 1.10% | 8.7% |
| 60 | -0.80 | -0.08 | -1.36% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.05 | -0.02 | 0.01 | 0.02 | -0.01 | 0.01 | -0.05 | 0.00 | -0.01 | 0.09 | 0.14 | 0.24 | 0.26 | 0.19 | 0.21 | 0.22 | 0.21 | 0.11 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.18 | -9.96 | -0.18 | -9.96 | 1.28 | 0.29 |
| 2013 | 0.16 | 0.92 | -9.76 | 0.92 | -9.76 | 0.18 | -0.92 |
| 2014 | 0.18 | 1.32 | -7.12 | 1.32 | -7.12 | -0.12 | -0.66 |
| 2015 | 0.40 | 2.66 | -6.04 | 2.66 | -6.04 | -1.04 | -1.80 |
| 2016 | 0.33 | 1.59 | -6.66 | 1.59 | -6.66 | 0.95 | -0.02 |
| 2017 | 0.10 | 2.04 | -8.24 | 2.04 | -8.24 | -1.36 | -2.43 |
| 2018 | 0.29 | 0.83 | -7.83 | 0.83 | -7.83 | 0.05 | -0.81 |
| 2019 | -0.17 | -1.41 | -9.32 | -1.41 | -9.32 | -1.38 | -2.24 |
| 2020 | 0.37 | 1.62 | -3.67 | 1.62 | -3.67 | -0.41 | -1.03 |
| 2021 | -0.20 | 0.14 | -5.52 | 0.14 | -5.52 | 0.66 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 54% of the gross P&L (20% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.51% against 1.44%).
- Against the market: long side -0.19% a year (Sharpe -0.10), short side 1.64% (Sharpe 0.75; positive = its names lagged the market); long share -13%. Raw: long 7.69%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.31 | 0.33 |
| mid | 46% | 0.66% | 0.68 | 0.34 |
| high | 32% | 0.47% | 0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | 5.8% | 2279 |
| MGNX@2013-10-10 | MGNX | -0.053% | -3.6% | 1739 |
| AMC@2013-12-18 | AMC | -0.048% | -3.3% | 1485 |
| KPTI@2013-11-06 | KPTI | -0.045% | -3.1% | 1690 |
| AGIO@2013-07-24 | AGIO | 0.045% | 3.1% | 1865 |
| CLF@2004-01-02 | CLF | -0.044% | -3.1% | 2211 |
| CTRN@2005-05-18 | CTRN | -0.043% | -3.0% | 2480 |
| ICPT@2012-10-11 | ICPT | -0.040% | -2.8% | 2008 |
| FIZ@2004-01-02 | FIZZ | -0.039% | -2.7% | 1468 |
| CTMX@2015-10-08 | CTMX | -0.038% | -2.6% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00240 | 281.1% | -0.6734% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00263 | 134.8% | 0.3546% | 2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00309 | 95.2% | -0.2942% | -2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00342 | 85.8% | -0.2939% | -2.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00319 | 85.3% | 0.2719% | 1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00256 | 92.7% | 0.2371% | 1.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00329 | -60.0% | 0.1973% | 1.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00317 | 62.1% | -0.1971% | -1.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00230 | 83.9% | 0.1931% | 1.3% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00350 | 53.2% | -0.1861% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.25 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **33,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
