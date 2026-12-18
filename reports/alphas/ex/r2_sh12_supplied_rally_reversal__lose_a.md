# r2_sh12_supplied_rally_reversal__lose_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3: among the bottom fifth of RR_3 / sigma only, score -A (mirror of __win_a: does the abnormal short ratio say more after a rise than after a fall?).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / -19% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.96 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.90 |
| residual Sharpe after momentum and reversal | 0.82 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 1.12 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 3.15 | 3.33 |
| P&L t-stat, gross, unsmoothed | 2.49 | 2.96 |
| Sharpe, gross, best-net half-life | 0.39 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.82** | 0.04 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.77 | 0.82 | 0.04 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | -0.09 | -0.01 | 0.05 | -0.19 | 0.35 | -0.12 | 0.27 | 0.16 | -0.16 | -0.18 | -0.09 | -0.14 | 0.08 | 0.26 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.96 | 0.77 | -13.98% | 15.54% | 123.3% |
| 2 | -3.58 | 0.37 | -5.77% | 6.11% | 48.5% |
| 5 | -2.19 | 0.31 | -3.11% | 3.29% | 26.1% |
| 10 | -1.45 | 0.24 | -1.98% | 2.06% | 16.4% |
| 20 | -0.95 | 0.22 | -1.31% | 1.36% | 10.8% |
| 40 | -0.54 | 0.30 | -0.79% | 0.98% | 7.8% |
| 60 | -0.32 | 0.39 | -0.49% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | -0.02 | -0.02 | 0.04 | 0.01 | 0.06 | 0.03 | 0.05 | 0.06 | 0.07 | 0.04 | 0.00 | 0.02 | 0.05 | -0.01 | -0.01 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.30 | -6.15 | 1.30 | -6.15 | 0.25 | -0.54 |
| 2013 | 0.41 | 2.64 | -6.02 | 2.64 | -6.02 | 0.83 | -0.02 |
| 2014 | 0.42 | 2.16 | -6.39 | 2.16 | -6.39 | 1.77 | 0.98 |
| 2015 | 0.22 | 0.09 | -7.22 | 0.09 | -7.22 | 0.70 | -0.07 |
| 2016 | 0.19 | 1.26 | -6.51 | 1.26 | -6.51 | 0.35 | -0.40 |
| 2017 | 0.29 | 1.97 | -5.60 | 1.97 | -5.60 | -0.21 | -1.12 |
| 2018 | -0.18 | -0.30 | -6.85 | -0.30 | -6.85 | 0.86 | 0.01 |
| 2019 | 0.29 | 0.86 | -5.53 | 0.86 | -5.53 | 0.86 | 0.13 |
| 2020 | -0.04 | 0.35 | -4.28 | 0.35 | -4.28 | -0.57 | -1.11 |
| 2021 | -0.11 | -1.13 | -6.98 | -1.13 | -6.98 | -0.06 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.20% against 1.81%).
- Against the market: long side 3.61% a year (Sharpe 1.08), short side -1.81% (Sharpe -0.50; positive = its names lagged the market); long share 201%. Raw: long 11.49%, short -9.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.20% | -0.12 | 0.33 |
| mid | 40% | 0.72% | 0.45 | 0.34 |
| high | 71% | 1.29% | 1.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.089% | -5.0% | 297 |
| INSM@2004-01-02 | INSM | -0.089% | -4.9% | 389 |
| STRP@2013-08-01 |  | -0.088% | -4.9% | 122 |
| BAS@2005-12-09 | BAS | -0.083% | -4.6% | 321 |
| EROS@2013-11-13 | EROS | 0.075% | 4.1% | 229 |
| ITCI@2014-01-31 | ITCI | -0.066% | -3.6% | 319 |
| INHX@2004-06-04 | INHX | 0.065% | 3.6% | 1 |
| BOLD@2016-07-20 | BOLD | -0.062% | -3.4% | 87 |
| GIII@2004-01-02 | GIII | -0.061% | -3.4% | 417 |
| ACMR@2017-11-03 | ACMR | 0.058% | 3.2% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00467 | 193.5% | -0.9037% | -5.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00553 | 151.2% | -0.8365% | -4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00535 | 145.0% | -0.7763% | -4.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00467 | 140.1% | 0.6538% | 3.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00516 | 106.0% | -0.5464% | -3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00421 | 119.6% | -0.5034% | -2.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00559 | -89.9% | -0.5024% | -2.8% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00528 | 87.3% | 0.4607% | 2.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00472 | 95.9% | -0.4525% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00310 | 146.0% | -0.4520% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.21 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **34,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
