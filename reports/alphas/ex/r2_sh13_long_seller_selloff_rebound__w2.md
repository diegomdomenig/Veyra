# r2_sh13_long_seller_selloff_rebound__w2

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 2 sessions (window plateau between 1 and 3).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.99 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.33 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 16% / 3% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.96 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.84 |
| residual Sharpe after momentum and reversal | 0.99 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.05 |
| rank IC x 100 | -0.09 | 0.14 |
| IC t-stat | -0.69 | 1.06 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.77 |
| Sharpe, gross, best-net half-life | 0.75 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.23 | **0.99** | 0.02 | 0.50 | 0.68 |
| unsmoothed (h0) | 1.17 | 0.86 | 0.01 | 0.47 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.26 | 0.08 | -0.09 | 0.02 | 0.22 | -0.32 | -0.52 | -0.09 | -0.15 | 0.14 | 0.24 | 0.16 | 0.18 | -0.02 | 0.44 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 1.17 | -8.94% | 11.67% | 92.6% |
| 2 | -1.25 | 1.23 | -2.84% | 5.37% | 42.6% |
| 5 | -0.52 | 1.13 | -1.11% | 3.27% | 25.9% |
| 10 | -0.16 | 1.06 | -0.33% | 2.28% | 18.1% |
| 20 | 0.01 | 0.92 | 0.02% | 1.67% | 13.3% |
| 40 | 0.05 | 0.75 | 0.12% | 1.29% | 10.3% |
| 60 | 0.04 | 0.65 | 0.09% | 1.14% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.14 | -0.21 | -0.28 | 0.08 | 0.05 | 0.00 | -0.06 | -0.02 | 0.03 | -0.01 | -0.12 | -0.10 | -0.06 | 0.08 | 0.08 | 0.02 | -0.20 | -0.17 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 2.81 | -1.17 | 3.46 | -4.42 | 1.83 | 1.12 |
| 2013 | -0.25 | 3.26 | -1.61 | 2.85 | -5.51 | 0.33 | -1.00 |
| 2014 | -0.24 | 1.04 | -1.99 | -0.01 | -6.84 | 0.08 | -0.73 |
| 2015 | 0.56 | 0.40 | -2.70 | 0.59 | -5.46 | -1.46 | -2.07 |
| 2016 | 0.06 | 0.22 | -3.20 | 0.30 | -5.93 | 2.11 | 1.18 |
| 2017 | -0.10 | 2.16 | -1.94 | 2.06 | -5.51 | 1.00 | -0.13 |
| 2018 | -0.21 | 1.95 | -1.54 | 1.51 | -5.24 | 0.16 | -0.80 |
| 2019 | -0.95 | -0.17 | -3.48 | -0.77 | -7.13 | 2.98 | 1.89 |
| 2020 | 0.56 | 2.14 | 0.95 | 2.57 | 0.41 | 1.01 | 0.62 |
| 2021 | -0.30 | 0.36 | -1.57 | 0.05 | -3.80 | 0.89 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.23

- Top 1% of name-days: 139% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.89% against 2.78%).
- Against the market: long side 2.33% a year (Sharpe 1.13), short side 0.44% (Sharpe 0.58; positive = its names lagged the market); long share 84%. Raw: long 10.21%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.24% | 0.25 | 0.33 |
| mid | 49% | 1.36% | 1.23 | 0.33 |
| high | 42% | 1.17% | 1.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.049% | 1.7% | 1736 |
| CVEw@2009-11-17 | CVE | -0.041% | -1.5% | 2305 |
| INHX@2004-06-04 |  | 0.039% | 1.4% | 32 |
| RUBI@2014-04-02 | MGNI | 0.035% | 1.3% | 940 |
| CHEF@2011-07-28 | CHEF | 0.033% | 1.2% | 794 |
| MOS@2004-10-25 | MOS | -0.032% | -1.2% | 2517 |
| OSG@2004-01-02 | OSG | -0.032% | -1.2% | 210 |
| VVI@2004-01-02 | VVI | -0.032% | -1.1% | 2499 |
| MAT@2004-01-02 | MAT | 0.031% | 1.1% | 2517 |
| RARX@2016-10-26 |  | 0.031% | 1.1% | 257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00268 | 140.1% | 0.3749% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00301 | 101.1% | 0.3047% | 1.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00468 | -54.0% | -0.2527% | -0.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00390 | 59.8% | 0.2335% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00242 | 87.3% | 0.2112% | 0.8% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00388 | 52.3% | 0.2029% | 0.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00343 | -58.4% | -0.2002% | -0.7% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00393 | 48.9% | 0.1920% | 0.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.00362 | -50.7% | -0.1838% | -0.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00296 | -61.9% | -0.1832% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 149% of the gross P&L (19% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.97% against 2.98%).
- Against the market: long side 2.31% a year (Sharpe 0.90), short side 0.67% (Sharpe 0.69; positive = its names lagged the market); long share 78%. Raw: long 10.19%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.18% | 0.17 | 0.33 |
| mid | 54% | 1.60% | 1.24 | 0.34 |
| high | 40% | 1.19% | 1.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.050% | 1.7% | 1736 |
| IMMU@2004-01-02 |  | 0.040% | 1.3% | 919 |
| ACHC@2011-11-01 | ACHC | 0.039% | 1.3% | 2264 |
| RARX@2016-10-26 |  | 0.038% | 1.3% | 253 |
| MAT@2004-01-02 | MAT | 0.037% | 1.2% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.037% | 1.2% | 1634 |
| PBYI@2012-10-19 | PBYI | 0.037% | 1.2% | 1949 |
| TCK@2006-06-29 | TECK | 0.036% | 1.2% | 2430 |
| ARWR@2004-09-03 | ARWR | 0.034% | 1.1% | 1425 |
| KPTI@2013-11-06 | KPTI | -0.034% | -1.1% | 1693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00366 | 101.1% | 0.3701% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00332 | 99.8% | 0.3308% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00358 | -81.4% | -0.2916% | -1.0% | yes |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00327 | 85.2% | 0.2787% | 0.9% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00400 | -65.9% | -0.2637% | -0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00295 | 86.9% | 0.2562% | 0.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00404 | -61.9% | -0.2505% | -0.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00438 | 57.0% | 0.2494% | 0.8% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00437 | 52.9% | 0.2313% | 0.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00393 | -54.0% | -0.2123% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.04 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **42,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
