# r2_sh13_long_seller_selloff_rebound__lose_lowa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3: among the bottom fifth of RR_3 / sigma only, score max(-A, 0) (which fallers short sellers stayed away from), not weighted by the size of the fall (gated).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.21 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.95 |
| residual Sharpe after momentum and reversal | 0.88 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 1.12 |
| rank IC x 100 | 0.16 | 0.15 |
| IC t-stat | 3.59 | 3.18 |
| P&L t-stat, gross, unsmoothed | 2.58 | 3.04 |
| Sharpe, gross, best-net half-life | 0.53 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.88** | 0.03 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.82 | 0.88 | 0.03 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | -0.12 | 0.01 | 0.03 | -0.19 | 0.34 | -0.09 | 0.26 | 0.17 | -0.15 | -0.18 | -0.07 | -0.13 | 0.06 | 0.25 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.21 | 0.82 | -13.96% | 15.55% | 123.5% |
| 2 | -3.73 | 0.48 | -5.73% | 6.22% | 49.4% |
| 5 | -2.23 | 0.44 | -3.03% | 3.38% | 26.8% |
| 10 | -1.41 | 0.39 | -1.86% | 2.13% | 16.9% |
| 20 | -0.86 | 0.38 | -1.16% | 1.41% | 11.2% |
| 40 | -0.44 | 0.45 | -0.63% | 1.02% | 8.1% |
| 60 | -0.22 | 0.53 | -0.34% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.09 | -0.01 | -0.02 | 0.03 | 0.00 | 0.05 | 0.03 | 0.06 | 0.05 | 0.06 | 0.05 | 0.02 | 0.03 | 0.07 | -0.02 | -0.03 | 0.05 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.12 | -6.43 | 1.12 | -6.43 | 0.28 | -0.54 |
| 2013 | 0.43 | 2.91 | -6.20 | 2.91 | -6.20 | 0.76 | -0.12 |
| 2014 | 0.38 | 2.30 | -6.24 | 2.30 | -6.24 | 1.80 | 0.99 |
| 2015 | 0.21 | 0.22 | -7.40 | 0.22 | -7.40 | 0.77 | -0.03 |
| 2016 | 0.13 | 0.94 | -7.04 | 0.94 | -7.04 | 0.48 | -0.30 |
| 2017 | 0.34 | 2.11 | -6.48 | 2.11 | -6.48 | 0.17 | -0.80 |
| 2018 | -0.14 | 0.21 | -7.05 | 0.21 | -7.05 | 1.23 | 0.32 |
| 2019 | 0.42 | 1.12 | -5.70 | 1.12 | -5.70 | 1.27 | 0.51 |
| 2020 | -0.08 | -0.11 | -4.83 | -0.11 | -4.83 | -0.80 | -1.40 |
| 2021 | -0.02 | -0.82 | -6.83 | -0.82 | -6.83 | 0.21 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 14% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.13% against 1.84%).
- Against the market: long side 3.66% a year (Sharpe 1.09), short side -1.81% (Sharpe -0.51; positive = its names lagged the market); long share 199%. Raw: long 11.53%, short -9.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.23% | -0.15 | 0.33 |
| mid | 46% | 0.85% | 0.55 | 0.34 |
| high | 67% | 1.23% | 1.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.082% | -4.4% | 321 |
| INSM@2004-01-02 | INSM | -0.075% | -4.1% | 389 |
| GIII@2004-01-02 | GIII | -0.068% | -3.7% | 417 |
| EROS@2013-11-13 | EROS | 0.066% | 3.6% | 229 |
| SSP@2004-01-02 | SSP | 0.063% | 3.4% | 444 |
| INHX@2004-06-04 | INHX | 0.062% | 3.4% | 1 |
| CHEF@2011-07-28 | CHEF | 0.060% | 3.3% | 152 |
| TRGP@2010-12-07 | TRGP | 0.058% | 3.1% | 626 |
| MGNX@2013-10-10 | MGNX | 0.057% | 3.1% | 366 |
| BLUE@2013-06-19 | BLUE | 0.057% | 3.1% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00402 | 193.5% | -0.7788% | -4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00442 | 140.1% | 0.6189% | 3.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00561 | -89.9% | -0.5045% | -2.7% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00323 | 151.2% | -0.4881% | -2.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00528 | 87.3% | 0.4613% | 2.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00517 | 86.9% | 0.4490% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00260 | 168.1% | -0.4379% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00282 | 146.0% | -0.4117% | -2.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00684 | 59.8% | 0.4091% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00236 | 171.6% | -0.4047% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.27 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **42,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
