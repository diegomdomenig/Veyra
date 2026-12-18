# r2_sh12_supplied_rally_reversal__flag

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; flag form, w = 3: among the top fifth of RR_3, -1 for the top third of A, +1 for the bottom third, 0 between; other names out (gated).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 11% / 19% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.27 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.40 |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -2.18 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / -0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.40 |
| residual Sharpe after momentum and reversal | 0.39 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.44 |
| rank IC x 100 | -0.11 | -0.09 |
| IC t-stat | -2.27 | -1.78 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.35 |
| Sharpe, gross, best-net half-life | -0.26 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.39** | -0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.39 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.18 | 0.00 | 0.01 | -0.02 | 0.08 | -0.06 | -0.03 | -0.21 | 0.16 | 0.04 | 0.04 | 0.01 | 0.07 | 0.01 | 0.13 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 0.32 | -15.37% | 15.89% | 126.1% |
| 2 | -3.87 | -0.06 | -6.64% | 6.29% | 49.9% |
| 5 | -2.61 | -0.25 | -4.03% | 3.40% | 27.0% |
| 10 | -1.92 | -0.31 | -2.85% | 2.15% | 17.0% |
| 20 | -1.45 | -0.33 | -2.18% | 1.43% | 11.4% |
| 40 | -1.11 | -0.28 | -1.74% | 1.05% | 8.3% |
| 60 | -0.96 | -0.26 | -1.59% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.09 | -0.07 | -0.07 | -0.09 | -0.10 | -0.07 | -0.05 | -0.00 | -0.05 | -0.10 | -0.10 | -0.08 | -0.00 | -0.05 | -0.14 | -0.00 | 0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | -1.83 | -10.20 | -1.83 | -10.20 | 0.78 | -0.06 |
| 2013 | -0.33 | -1.02 | -9.33 | -1.02 | -9.33 | 0.96 | 0.12 |
| 2014 | 0.03 | 0.64 | -6.39 | 0.64 | -6.39 | -0.61 | -1.26 |
| 2015 | 0.07 | 2.23 | -5.10 | 2.23 | -5.10 | -1.19 | -1.94 |
| 2016 | 0.09 | 1.05 | -6.53 | 1.05 | -6.53 | -0.13 | -0.97 |
| 2017 | -0.07 | 0.01 | -8.01 | 0.01 | -8.01 | -1.92 | -2.81 |
| 2018 | 0.09 | 0.94 | -5.65 | 0.94 | -5.65 | 0.26 | -0.48 |
| 2019 | -0.04 | -0.04 | -6.25 | -0.04 | -6.25 | -1.71 | -2.45 |
| 2020 | -0.08 | 0.86 | -4.01 | 0.86 | -4.01 | 0.07 | -0.47 |
| 2021 | -0.29 | -0.14 | -5.90 | -0.14 | -5.90 | 0.48 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.88% against 0.78%).
- Against the market: long side -1.54% a year (Sharpe -0.47), short side 2.31% (Sharpe 0.71; positive = its names lagged the market); long share -200%. Raw: long 6.34%, short -5.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.65% | 0.38 | 0.35 |
| mid | 39% | 0.30% | 0.19 | 0.34 |
| high | -23% | -0.18% | -0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | 0.095% | 12.2% | 605 |
| KPTI@2013-11-06 | KPTI | -0.091% | -11.7% | 504 |
| CYH@2004-01-02 | CYH | 0.075% | 9.7% | 487 |
| FSLR@2006-11-17 | FSLR | -0.065% | -8.4% | 707 |
| ZONA@2004-01-02 | RPRX | 0.065% | 8.4% | 206 |
| EGHT@2004-01-02 | EGHT | 0.064% | 8.3% | 601 |
| ENDP@2004-01-02 | ENDP | 0.064% | 8.3% | 523 |
| PI@2016-07-21 | PI | 0.062% | 8.0% | 369 |
| THC@2004-01-02 | THC | -0.060% | -7.8% | 693 |
| SEDG@2015-03-26 | SEDG | -0.059% | -7.6% | 457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00384 | 281.1% | -1.0801% | -14.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00475 | 130.0% | -0.6179% | -8.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00518 | 92.4% | -0.4786% | -6.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00376 | 103.9% | 0.3906% | 5.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00353 | 109.7% | -0.3876% | -5.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00338 | 112.4% | 0.3799% | 4.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00395 | 96.0% | -0.3795% | -4.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00410 | 91.1% | 0.3737% | 4.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00497 | 74.6% | -0.3710% | -4.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00447 | 83.0% | 0.3706% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.08 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **34,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
