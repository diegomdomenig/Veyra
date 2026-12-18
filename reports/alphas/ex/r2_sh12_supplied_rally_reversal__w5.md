# r2_sh12_supplied_rally_reversal__w5

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 5 sessions (catalogue window).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 19% / -20% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.90 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.45 |
| residual Sharpe after momentum and reversal | 0.32 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.41 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.02 | 1.00 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.41 |
| Sharpe, gross, best-net half-life | 0.20 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.32** | -0.01 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.42 | 0.32 | -0.01 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | -0.06 | -0.01 | 0.04 | 0.05 | -0.23 | -0.10 | -0.28 | 0.12 | 0.13 | 0.13 | 0.07 | 0.13 | -0.08 | 0.18 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.90 | 0.42 | -8.91% | 9.30% | 73.8% |
| 2 | -3.08 | 0.27 | -4.20% | 4.31% | 34.2% |
| 5 | -2.04 | 0.17 | -2.63% | 2.60% | 20.6% |
| 10 | -1.38 | 0.21 | -1.73% | 1.75% | 13.9% |
| 20 | -1.01 | 0.16 | -1.29% | 1.24% | 9.8% |
| 40 | -0.68 | 0.21 | -0.92% | 0.95% | 7.5% |
| 60 | -0.56 | 0.20 | -0.81% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.02 | 0.03 | 0.05 | 0.03 | -0.02 | -0.01 | -0.04 | -0.01 | 0.08 | 0.15 | 0.16 | 0.23 | 0.22 | 0.27 | 0.23 | 0.16 | 0.17 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.79 | -8.21 | -0.79 | -8.21 | 0.71 | -0.18 |
| 2013 | -0.00 | -0.21 | -9.09 | -0.21 | -9.09 | 0.24 | -0.77 |
| 2014 | 0.14 | 1.61 | -5.58 | 1.61 | -5.58 | 1.13 | 0.29 |
| 2015 | 0.37 | 1.94 | -5.07 | 1.94 | -5.07 | -0.70 | -1.44 |
| 2016 | 0.16 | 0.89 | -5.77 | 0.89 | -5.77 | 0.81 | -0.10 |
| 2017 | 0.23 | 1.11 | -6.59 | 1.11 | -6.59 | -0.85 | -1.86 |
| 2018 | 0.20 | 0.96 | -5.96 | 0.96 | -5.96 | 0.49 | -0.33 |
| 2019 | -0.09 | -2.20 | -9.62 | -2.20 | -9.62 | -1.27 | -2.09 |
| 2020 | 0.10 | 0.84 | -3.23 | 0.84 | -3.23 | -0.15 | -0.71 |
| 2021 | -0.36 | -0.19 | -5.16 | -0.19 | -5.16 | 1.29 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 28% of the gross P&L (19% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.57% against 0.64%).
- Against the market: long side -0.78% a year (Sharpe -0.38), short side 1.42% (Sharpe 0.64; positive = its names lagged the market); long share -122%. Raw: long 7.10%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.14% | 0.14 | 0.32 |
| mid | 46% | 0.29% | 0.30 | 0.34 |
| high | 33% | 0.21% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.094% | 14.7% | 2275 |
| AMC@2013-12-18 | AMC | -0.047% | -7.5% | 1481 |
| TLRY@2018-07-19 | TLRY | -0.046% | -7.3% | 578 |
| YELL@2004-01-02 | YRCW | -0.045% | -7.0% | 1381 |
| FIZ@2004-01-02 | FIZZ | -0.042% | -6.6% | 1466 |
| EDIT@2016-02-03 | EDIT | -0.040% | -6.3% | 1214 |
| SFIX@2017-11-17 | SFIX | -0.039% | -6.1% | 791 |
| WLK@2004-08-11 | WLK | 0.039% | 6.1% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.037% | -5.9% | 2441 |
| AGIO@2013-07-24 | AGIO | 0.037% | 5.7% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00282 | 134.8% | 0.3798% | 6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00286 | 95.2% | -0.2725% | -4.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00302 | -86.4% | 0.2609% | 4.1% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00301 | -84.5% | -0.2543% | -4.0% | yes |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00325 | -73.9% | 0.2400% | 3.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00257 | 92.7% | 0.2379% | 3.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00279 | 81.1% | 0.2265% | 3.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00254 | 87.7% | 0.2225% | 3.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00350 | -62.3% | -0.2181% | -3.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00272 | -75.9% | 0.2066% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **33,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
