# r2_al48_pat_grant_window_return__ctrl_rev21

AL48 control: 1-month reversal, -sum of industry-adjusted returns over the last 21 sessions / (sigma63 * sqrt(days)), on E_pat.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.01 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.56% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.00% / 0.10% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.93 | 0.65 |
| residual Sharpe after momentum and reversal | 0.79 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.72 |
| rank IC x 100 | 0.20 | 0.27 |
| IC t-stat | 1.11 | 1.27 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.09 |
| Sharpe, gross, best-net half-life | 0.85 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.36 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.79** | -0.20 | 0.52 | 0.36 |
| unsmoothed (h0) | 0.93 | 0.64 | -0.14 | 0.68 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.01 | -0.11 | 0.06 | 0.23 | -0.30 | -0.35 | -0.06 | -0.31 | 0.17 | 0.24 | 0.17 | 0.16 | -0.07 | 0.36 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.93 | -0.36% | 3.59% | 28.5% |
| 2 | 0.42 | 0.96 | 1.51% | 1.72% | 13.6% |
| 5 | 0.43 | 0.85 | 1.56% | 1.27% | 10.1% |
| 10 | 0.29 | 0.63 | 1.11% | 1.02% | 8.1% |
| 20 | 0.07 | 0.33 | 0.28% | 0.82% | 6.5% |
| 40 | -0.14 | 0.06 | -0.63% | 0.66% | 5.3% |
| 60 | -0.24 | -0.06 | -1.14% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.20 | 0.21 | 0.21 | 0.17 | 0.14 | 0.11 | 0.12 | 0.10 | 0.11 | -0.04 | -0.12 | -0.18 | -0.16 | -0.15 | -0.16 | -0.21 | -0.28 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.45 | 0.64 | 1.52 | -0.13 | 1.81 | 1.22 |
| 2013 | 0.11 | -0.89 | -1.79 | -0.86 | -2.68 | -0.77 | -1.44 |
| 2014 | 0.13 | 0.20 | -0.53 | 0.35 | -1.08 | -0.02 | -0.56 |
| 2015 | -0.34 | 0.24 | -0.38 | 0.26 | -0.96 | -0.03 | -0.50 |
| 2016 | 1.16 | 2.52 | 1.81 | 2.59 | 1.19 | 2.16 | 1.63 |
| 2017 | 0.33 | 1.19 | 0.45 | 1.20 | -0.26 | 0.91 | 0.35 |
| 2018 | -0.49 | 0.01 | -0.74 | 0.36 | -1.16 | -0.10 | -0.63 |
| 2019 | 0.40 | 1.45 | 0.81 | 0.82 | -0.45 | 1.42 | 0.92 |
| 2020 | 0.30 | 1.57 | 1.28 | 1.72 | 1.20 | 1.33 | 1.10 |
| 2021 | -0.00 | 1.31 | 0.84 | 0.88 | 0.02 | 1.36 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.56% against 3.47%).
- Against the market: long side 3.24% a year (Sharpe 1.25), short side 0.25% (Sharpe 0.08; positive = its names lagged the market); long share 93%. Raw: long 11.10%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.02% | 0.76 | 0.25 |
| mid | 26% | 0.91% | 0.60 | 0.30 |
| high | 44% | 1.54% | 0.75 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.120% | 3.5% | 1963 |
| ICPT@2012-10-11 | ICPT | -0.080% | -2.3% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.076% | 2.2% | 1826 |
| TDSC@2004-01-02 | DDD | -0.067% | -1.9% | 2434 |
| MNK@2013-07-01 | MNK | -0.065% | -1.9% | 1302 |
| FARO@2004-01-02 | FARO | 0.063% | 1.8% | 2517 |
| HTI@2004-11-01 | HALO | 0.063% | 1.8% | 2517 |
| VECO@2004-01-02 | VECO | 0.063% | 1.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.062% | -1.8% | 901 |
| OSTK@2004-01-02 | OSTK | -0.060% | -1.7% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00294 | 281.1% | -0.8255% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00353 | 193.5% | -0.6837% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00355 | 130.4% | 0.4636% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00250 | 170.8% | 0.4267% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00144 | 295.4% | -0.4249% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00245 | 171.6% | 0.4207% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00282 | 130.0% | 0.3670% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00284 | 119.6% | 0.3391% | 1.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00394 | -75.9% | 0.2993% | 0.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00328 | -85.4% | -0.2800% | -0.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.60% against 3.49%).
- Against the market: long side 3.32% a year (Sharpe 1.24), short side 0.19% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 11.17%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.03% | 0.76 | 0.25 |
| mid | 28% | 0.97% | 0.62 | 0.30 |
| high | 43% | 1.48% | 0.71 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.114% | 3.3% | 1963 |
| PTCT@2013-06-20 | PTCT | 0.081% | 2.3% | 1826 |
| VECO@2004-01-02 | VECO | 0.074% | 2.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.074% | -2.1% | 901 |
| ICPT@2012-10-11 | ICPT | -0.068% | -2.0% | 2014 |
| TDSC@2004-01-02 | DDD | -0.062% | -1.8% | 2434 |
| MNK@2013-07-01 | MNK | -0.061% | -1.7% | 1302 |
| MGNX@2013-10-10 | MGNX | 0.061% | 1.7% | 1742 |
| FARO@2004-01-02 | FARO | 0.061% | 1.7% | 2517 |
| CYTK@2004-04-29 | CYTK | 0.057% | 1.6% | 1155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00278 | 281.1% | -0.7812% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00330 | 193.5% | -0.6379% | -1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00340 | 130.4% | 0.4440% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00237 | 170.8% | 0.4039% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00225 | 171.6% | 0.3869% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00128 | 295.4% | -0.3768% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00282 | 119.6% | 0.3371% | 1.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00396 | -75.9% | 0.3006% | 0.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00400 | -66.0% | -0.2642% | -0.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00312 | 78.6% | -0.2455% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.17 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **43,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
