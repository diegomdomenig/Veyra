# r2_fl28_rare_item_reaction_drift__gated

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+10; only names with a live event are ranked (others neutral).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.30 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 16% / 52% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.27 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.16 | 0.09 |
| residual Sharpe after momentum and reversal | 0.23 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.33 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.75 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.28 |
| Sharpe, gross, best-net half-life | 0.06 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.23** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.23 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | -0.00 | -0.01 | -0.02 | -0.04 | -0.01 | -0.04 | -0.02 | -0.04 | 0.01 | 0.03 | 0.02 | 0.04 | -0.01 | 0.01 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 0.16 | -3.98% | 4.03% | 32.0% |
| 2 | -1.54 | 0.23 | -2.55% | 2.68% | 21.3% |
| 5 | -1.30 | 0.22 | -1.89% | 1.96% | 15.6% |
| 10 | -0.99 | 0.25 | -1.30% | 1.39% | 11.0% |
| 20 | -0.72 | 0.25 | -0.88% | 0.94% | 7.5% |
| 40 | -0.63 | 0.14 | -0.75% | 0.67% | 5.3% |
| 60 | -0.61 | 0.06 | -0.74% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.06 | 0.05 | 0.05 | 0.04 | 0.04 | 0.03 | 0.05 | 0.04 | -0.01 | -0.01 | 0.02 | -0.01 | -0.03 | -0.02 | -0.01 | -0.02 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.13 | -2.29 | -1.07 | -3.64 | -1.88 | -2.70 |
| 2013 | -0.14 | 0.85 | -0.26 | 0.55 | -2.04 | 0.00 | -0.76 |
| 2014 | 0.03 | 0.41 | -0.73 | 1.83 | -1.35 | 1.01 | 0.22 |
| 2015 | 0.11 | -0.29 | -1.32 | -0.72 | -3.07 | -0.16 | -0.89 |
| 2016 | 0.13 | 1.38 | 0.41 | 1.87 | -0.47 | 0.26 | -0.42 |
| 2017 | 0.24 | 0.73 | -0.33 | -0.20 | -2.58 | 0.95 | 0.25 |
| 2018 | 0.29 | 2.83 | 1.83 | 2.33 | 0.08 | 1.65 | 0.94 |
| 2019 | -0.09 | -0.97 | -2.00 | -0.49 | -2.67 | -1.43 | -2.13 |
| 2020 | -0.02 | -0.17 | -0.84 | -0.88 | -2.53 | 0.11 | -0.37 |
| 2021 | -0.04 | -0.94 | -1.94 | -0.69 | -2.70 | -0.05 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 19% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.35% against 0.31%).
- Against the market: long side -0.19% a year (Sharpe -0.19), short side 0.50% (Sharpe 0.50; positive = its names lagged the market); long share -62%. Raw: long 7.66%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.22% | -0.28 | 0.30 |
| mid | 203% | 0.64% | 0.77 | 0.32 |
| high | -34% | -0.11% | -0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.065% | -20.8% | 684 |
| ITCI@2014-01-31 | ITCI | 0.054% | 17.2% | 1593 |
| TDSC@2004-01-02 | DDD | -0.049% | -15.8% | 2383 |
| NAV@2004-01-02 |  | 0.048% | 15.5% | 2411 |
| LC@2014-12-11 | LC | 0.047% | 15.0% | 731 |
| LCC@2005-09-27 | AAL | 0.046% | 14.7% | 2516 |
| TRN@2004-01-02 | TRN | 0.046% | 14.6% | 2517 |
| VIA.B@2004-01-02 | VIAC | -0.041% | -13.2% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.040% | 12.8% | 1562 |
| SRNE@2013-10-25 | SRNE | 0.039% | 12.3% | 870 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00349 | 86.9% | 0.3031% | 9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2862% | 9.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00283 | -85.4% | -0.2416% | -7.7% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00297 | -81.2% | 0.2410% | 7.7% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00238 | 92.6% | -0.2206% | -7.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00199 | 98.0% | -0.1951% | -6.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00264 | 70.5% | -0.1859% | -6.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00270 | 66.2% | 0.1785% | 5.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00257 | -69.4% | -0.1782% | -5.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00381 | -44.4% | -0.1694% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.51% against 0.30%).
- Against the market: long side -0.41% a year (Sharpe -0.26), short side 0.72% (Sharpe 0.43; positive = its names lagged the market); long share -134%. Raw: long 7.40%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -83% | -0.25% | -0.20 | 0.29 |
| mid | 210% | 0.63% | 0.48 | 0.32 |
| high | -26% | -0.08% | -0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.087% | -29.1% | 567 |
| CWEI@2004-01-02 |  | 0.084% | 28.0% | 403 |
| NXST@2004-01-02 | NXST | -0.071% | -23.7% | 923 |
| ATW@2004-01-02 |  | 0.069% | 22.9% | 782 |
| THRX@2004-10-05 | INVA | -0.067% | -22.4% | 1122 |
| NBR@2004-01-02 | NBR | -0.066% | -22.0% | 848 |
| ADS@2004-01-02 | ADS | -0.064% | -21.5% | 2054 |
| VVUS@2004-01-02 | VVUS | 0.063% | 21.1% | 389 |
| CADE@2017-04-13 | CADE | 0.062% | 20.5% | 280 |
| HAL@2004-01-02 | HAL | 0.061% | 20.3% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00453 | 172.2% | -0.7809% | -26.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00585 | -81.2% | 0.4746% | 15.8% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00587 | -69.4% | -0.4073% | -13.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00343 | 103.9% | -0.3567% | -11.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00411 | -85.4% | -0.3505% | -11.7% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00453 | 70.5% | -0.3195% | -10.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00332 | 96.0% | -0.3185% | -10.6% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00656 | -48.4% | 0.3178% | 10.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00555 | 57.0% | 0.3166% | 10.6% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | -0.00600 | -52.0% | 0.3116% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.05 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **22,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
