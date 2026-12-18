# r2_sh12_supplied_rally_reversal__w1

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 1 session (catalogue window).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 20% / -15% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.92 |
| Sharpe, net, traded one session later | -1.17 |
| Sharpe, net of the cost model ($100M) | -2.45 |
| annual return, net of 5 bps | -2.22% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.90 |
| residual Sharpe after momentum and reversal | 0.87 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.05 |
| rank IC x 100 | 0.20 | 0.16 |
| IC t-stat | 2.91 | 2.58 |
| P&L t-stat, gross, unsmoothed | 2.73 | 2.71 |
| Sharpe, gross, best-net half-life | -0.37 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.15 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.87** | -0.03 | 0.07 | 0.03 |
| unsmoothed (h0) | 0.95 | 0.87 | -0.03 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | 0.00 | -0.05 | 0.05 | 0.13 | -0.37 | -0.14 | -0.35 | 0.03 | 0.15 | 0.19 | 0.09 | 0.17 | -0.09 | 0.27 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.92 | 0.95 | -17.89% | 19.19% | 152.3% |
| 2 | -4.97 | 0.53 | -6.67% | 7.14% | 56.6% |
| 5 | -2.98 | 0.15 | -4.00% | 3.96% | 31.4% |
| 10 | -2.06 | -0.02 | -2.89% | 2.62% | 20.8% |
| 20 | -1.59 | -0.21 | -2.42% | 1.85% | 14.7% |
| 40 | -1.28 | -0.32 | -2.23% | 1.42% | 11.3% |
| 60 | -1.15 | -0.37 | -2.22% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.00 | -0.02 | 0.07 | -0.01 | 0.09 | 0.12 | -0.01 | -0.00 | 0.07 | 0.07 | 0.14 | 0.23 | 0.08 | 0.17 | 0.14 | 0.17 | 0.22 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.68 | -12.04 | 2.68 | -12.04 | -0.03 | -0.82 |
| 2013 | -0.00 | 1.83 | -14.37 | 1.83 | -14.37 | 1.36 | 0.11 |
| 2014 | 0.34 | 1.02 | -11.03 | 1.02 | -11.03 | -0.82 | -1.37 |
| 2015 | 0.74 | 3.07 | -10.44 | 3.07 | -10.44 | -1.82 | -2.68 |
| 2016 | 0.45 | 2.66 | -10.24 | 2.66 | -10.24 | 0.69 | -0.39 |
| 2017 | 0.05 | 1.78 | -14.52 | 1.78 | -14.52 | -1.42 | -2.58 |
| 2018 | 0.11 | -0.68 | -15.07 | -0.68 | -15.07 | 0.24 | -0.68 |
| 2019 | -0.17 | -1.03 | -13.77 | -1.03 | -13.77 | -0.78 | -1.81 |
| 2020 | 0.29 | 0.50 | -7.27 | 0.50 | -7.27 | -0.91 | -1.51 |
| 2021 | -0.03 | -0.52 | -9.40 | -0.52 | -9.40 | 0.21 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 64% of the gross P&L (20% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.72% against 1.55%).
- Against the market: long side 0.84% a year (Sharpe 0.47), short side 0.71% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 8.72%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.65% | 0.61 | 0.33 |
| mid | 39% | 0.60% | 0.58 | 0.34 |
| high | 19% | 0.29% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.076% | -4.9% | 1741 |
| ICPT@2012-10-11 | ICPT | -0.069% | -4.4% | 2012 |
| LE@2014-04-07 | LE | -0.052% | -3.3% | 1699 |
| DXPE@2004-01-02 | DXPE | -0.045% | -2.9% | 2088 |
| CNC@2004-01-02 | CNC | 0.045% | 2.9% | 2517 |
| PETS@2004-01-23 | PETS | -0.040% | -2.6% | 2517 |
| GGC@2004-01-02 |  | 0.039% | 2.5% | 1175 |
| CRR@2004-01-02 | CRR | 0.038% | 2.5% | 1721 |
| TGI@2004-01-02 | TGI | -0.037% | -2.4% | 2517 |
| CVM@2004-01-02 | CVM | -0.037% | -2.4% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00338 | 281.1% | -0.9500% | -6.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00241 | 230.9% | -0.5559% | -3.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00295 | -92.8% | 0.2734% | 1.8% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00396 | 67.9% | -0.2691% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00283 | 92.7% | 0.2628% | 1.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00375 | -67.2% | -0.2523% | -1.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00324 | 72.4% | 0.2349% | 1.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00263 | 86.9% | -0.2289% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00114 | 199.7% | -0.2282% | -1.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00273 | 83.4% | -0.2278% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.25 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **33,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
