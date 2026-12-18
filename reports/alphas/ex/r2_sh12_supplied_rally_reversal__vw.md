# r2_sh12_supplied_rally_reversal__vw

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3; A from the volume-weighted short ratio over the 3 sessions against the stock's 63 sessions before them (SH3: volume weighting helped the fast band).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 20% / -3% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.61 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.97 |
| residual Sharpe after momentum and reversal | 0.96 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.03 |
| rank IC x 100 | 0.18 | 0.14 |
| IC t-stat | 2.51 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.00 | 2.89 |
| Sharpe, gross, best-net half-life | -0.02 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.96** | -0.02 | 0.08 | 0.04 |
| unsmoothed (h0) | 1.06 | 0.96 | -0.02 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.11 | -0.11 | -0.01 | 0.05 | -0.02 | -0.29 | -0.10 | -0.29 | 0.12 | 0.13 | 0.16 | 0.12 | 0.16 | -0.09 | 0.18 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.61 | 1.06 | -10.51% | 11.95% | 94.8% |
| 2 | -3.50 | 0.57 | -4.76% | 5.29% | 42.0% |
| 5 | -2.20 | 0.35 | -2.85% | 3.05% | 24.2% |
| 10 | -1.49 | 0.25 | -1.95% | 2.03% | 16.1% |
| 20 | -1.12 | 0.10 | -1.54% | 1.43% | 11.3% |
| 40 | -0.86 | 0.02 | -1.31% | 1.09% | 8.7% |
| 60 | -0.76 | -0.02 | -1.25% | 0.96% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.08 | 0.01 | 0.06 | 0.06 | 0.01 | 0.04 | -0.03 | 0.01 | 0.01 | 0.08 | 0.14 | 0.23 | 0.25 | 0.20 | 0.23 | 0.19 | 0.18 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.07 | -9.41 | 0.07 | -9.41 | 1.48 | 0.51 |
| 2013 | 0.28 | 1.64 | -9.11 | 1.64 | -9.11 | 0.39 | -0.69 |
| 2014 | 0.09 | 1.26 | -7.21 | 1.26 | -7.21 | -0.18 | -0.74 |
| 2015 | 0.47 | 3.49 | -5.23 | 3.49 | -5.23 | -0.66 | -1.42 |
| 2016 | 0.28 | 1.72 | -6.68 | 1.72 | -6.68 | 0.68 | -0.30 |
| 2017 | 0.15 | 2.02 | -8.13 | 2.02 | -8.13 | -1.11 | -2.18 |
| 2018 | 0.33 | 1.04 | -7.81 | 1.04 | -7.81 | -0.03 | -0.87 |
| 2019 | -0.12 | -1.24 | -9.31 | -1.24 | -9.31 | -0.93 | -1.80 |
| 2020 | 0.43 | 1.62 | -3.54 | 1.62 | -3.54 | -0.48 | -1.11 |
| 2021 | -0.22 | -0.06 | -5.54 | -0.06 | -5.54 | 0.51 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 43% of the gross P&L (20% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.71% against 1.69%).
- Against the market: long side -0.16% a year (Sharpe -0.08), short side 1.86% (Sharpe 0.85; positive = its names lagged the market); long share -10%. Raw: long 7.72%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.45% | 0.45 | 0.33 |
| mid | 42% | 0.70% | 0.71 | 0.33 |
| high | 32% | 0.53% | 0.59 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.084% | 5.0% | 2279 |
| AMC@2013-12-18 | AMC | -0.050% | -3.0% | 1485 |
| MGNX@2013-10-10 | MGNX | -0.048% | -2.8% | 1739 |
| CTMX@2015-10-08 | CTMX | -0.043% | -2.6% | 943 |
| KPTI@2013-11-06 | KPTI | -0.043% | -2.6% | 1690 |
| AGIO@2013-07-24 | AGIO | 0.043% | 2.5% | 1865 |
| RVNC@2014-02-06 | RVNC | 0.041% | 2.4% | 1507 |
| CLF@2004-01-02 | CLF | -0.040% | -2.3% | 2211 |
| CTRN@2005-05-18 | CTRN | -0.039% | -2.3% | 2480 |
| ARNA@2004-01-02 | ARNA | 0.037% | 2.2% | 1605 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00235 | 281.1% | -0.6602% | -3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00262 | 134.8% | 0.3528% | 2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00321 | 95.2% | -0.3058% | -1.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00345 | 85.8% | -0.2961% | -1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00311 | 85.3% | 0.2657% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00270 | 92.7% | 0.2503% | 1.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00292 | -78.8% | 0.2304% | 1.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00335 | 62.1% | -0.2078% | -1.2% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00283 | 71.6% | 0.2026% | 1.2% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00366 | 53.2% | -0.1946% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.27 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **34,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
