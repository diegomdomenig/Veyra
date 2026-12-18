# r2_sh12_supplied_rally_reversal__win_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3: among the top fifth of RR_3 / sigma only, score -A (which winners short sellers leaned against), not weighted by the size of the rise (gated).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 11% / 27% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.06 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -1.63% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.47 |
| residual Sharpe after momentum and reversal | 0.51 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.52 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -1.24 | -1.66 |
| P&L t-stat, gross, unsmoothed | 1.43 | 1.53 |
| Sharpe, gross, best-net half-life | -0.38 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.51** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.51 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | 0.05 | -0.02 | 0.03 | 0.09 | -0.05 | -0.09 | -0.20 | 0.14 | 0.03 | 0.04 | -0.01 | 0.06 | 0.01 | 0.13 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.06 | 0.44 | -15.01% | 15.70% | 124.6% |
| 2 | -4.47 | -0.14 | -6.62% | 6.16% | 48.9% |
| 5 | -3.01 | -0.29 | -3.93% | 3.31% | 26.3% |
| 10 | -2.14 | -0.30 | -2.70% | 2.07% | 16.4% |
| 20 | -1.61 | -0.34 | -2.05% | 1.36% | 10.8% |
| 40 | -1.26 | -0.34 | -1.69% | 0.98% | 7.8% |
| 60 | -1.16 | -0.38 | -1.63% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.12 | -0.10 | -0.11 | -0.05 | -0.10 | -0.04 | -0.03 | -0.04 | -0.06 | -0.13 | -0.09 | -0.00 | 0.03 | -0.02 | -0.01 | 0.04 | 0.01 | -0.01 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.90 | -11.29 | -1.90 | -11.29 | 0.17 | -0.76 |
| 2013 | -0.18 | -0.12 | -9.06 | -0.12 | -9.06 | 0.52 | -0.48 |
| 2014 | 0.09 | 0.61 | -7.12 | 0.61 | -7.12 | -0.84 | -1.50 |
| 2015 | 0.23 | 2.66 | -5.71 | 2.66 | -5.71 | -0.94 | -1.78 |
| 2016 | 0.04 | 1.23 | -6.58 | 1.23 | -6.58 | -0.25 | -1.16 |
| 2017 | -0.06 | 0.98 | -7.65 | 0.98 | -7.65 | -1.95 | -2.95 |
| 2018 | -0.06 | 0.38 | -7.68 | 0.38 | -7.68 | -0.83 | -1.73 |
| 2019 | -0.16 | -0.66 | -8.27 | -0.66 | -8.27 | -1.59 | -2.44 |
| 2020 | -0.04 | 1.06 | -4.07 | 1.06 | -4.07 | 0.08 | -0.49 |
| 2021 | -0.10 | -0.20 | -6.81 | -0.20 | -6.81 | 0.86 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 90% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.01% against 0.94%).
- Against the market: long side -1.35% a year (Sharpe -0.42), short side 2.28% (Sharpe 0.74; positive = its names lagged the market); long share -143%. Raw: long 6.53%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.45% | 0.32 | 0.32 |
| mid | 16% | 0.15% | 0.10 | 0.34 |
| high | 36% | 0.34% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.086% | -9.1% | 370 |
| AGIO@2013-07-24 | AGIO | 0.080% | 8.5% | 391 |
| SA@2004-04-20 | SA | 0.070% | 7.5% | 582 |
| MGNX@2013-10-10 | MGNX | -0.065% | -7.0% | 289 |
| RVNC@2014-02-06 | RVNC | 0.065% | 6.9% | 315 |
| EGHT@2004-01-02 | EGHT | 0.064% | 6.9% | 474 |
| SGMO@2004-01-02 | SGMO | 0.063% | 6.7% | 346 |
| FTK@2005-07-27 | FTK | -0.061% | -6.5% | 337 |
| LEAP@2005-06-29 |  | 0.061% | 6.5% | 136 |
| ENOC@2007-05-18 | ENOC | 0.058% | 6.2% | 173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00467 | 281.1% | -1.3137% | -14.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00466 | 85.8% | -0.4001% | -4.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00430 | 85.3% | 0.3671% | 3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00287 | 112.4% | 0.3224% | 3.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00603 | -51.9% | -0.3126% | -3.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00373 | 83.9% | 0.3125% | 3.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00470 | 62.9% | 0.2960% | 3.2% |  |
| 2015-11-05 | ENOC@2007-05-18 | ENOC | -0.00753 | -38.6% | 0.2907% | 3.1% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | 0.00694 | -39.0% | -0.2711% | -2.9% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.00503 | 52.4% | 0.2634% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.04 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **34,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
