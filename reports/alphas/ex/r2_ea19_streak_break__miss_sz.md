# r2_ea19_streak_break__miss_sz

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; the broken beat runs only, times min(|SZ|, 3); held 42 sessions (pairs with __ctrl_miss).

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.28 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.24 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -261% / 29% / -34% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.25 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.06 | 0.05 |
| residual Sharpe after momentum and reversal | 0.28 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.15 |
| rank IC x 100 | 0.12 | 0.08 |
| IC t-stat | 0.63 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.15 |
| Sharpe, gross, best-net half-life | 0.34 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.34 | **0.28** | 0.08 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.06 | -0.03 | 0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | 0.11 | -0.05 | 0.01 | -0.02 | 0.18 | -0.02 | -0.01 | 0.04 | -0.04 | -0.06 | -0.11 | -0.03 | 0.01 | 0.06 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.06 | -0.96% | 0.92% | 7.3% |
| 2 | -0.42 | 0.06 | -0.74% | 0.69% | 5.5% |
| 5 | -0.26 | 0.17 | -0.47% | 0.61% | 4.8% |
| 10 | -0.11 | 0.24 | -0.22% | 0.50% | 4.0% |
| 20 | 0.03 | 0.34 | 0.06% | 0.36% | 2.9% |
| 40 | -0.03 | 0.29 | -0.04% | 0.31% | 2.5% |
| 60 | -0.16 | 0.17 | -0.23% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.18 | 0.29 | 0.28 | 0.31 | 0.23 | 0.20 | 0.31 | 0.32 | 0.33 | 0.32 | 0.27 | 0.30 | 0.31 | 0.21 | 0.23 | 0.27 | 0.23 | 0.28 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.29 | -0.03 | -0.28 | 0.35 | -0.03 | -0.03 | -0.28 |
| 2014 | -0.29 | -1.01 | -1.42 | -0.58 | -1.31 | -1.01 | -1.42 |
| 2015 | -0.58 | 0.02 | -0.30 | 0.99 | 0.26 | 0.02 | -0.30 |
| 2016 | -0.04 | -0.10 | -0.45 | -0.26 | -0.91 | -0.10 | -0.45 |
| 2017 | 0.52 | -0.01 | -0.42 | -0.73 | -1.48 | -0.01 | -0.42 |
| 2018 | 0.63 | 1.40 | 1.09 | 0.65 | -0.09 | 1.40 | 1.09 |
| 2019 | 0.25 | -0.20 | -0.57 | 0.34 | -0.53 | -0.20 | -0.57 |
| 2020 | 0.17 | 0.80 | 0.50 | -0.23 | -0.69 | 0.80 | 0.50 |
| 2021 | 0.26 | 1.51 | 1.21 | 0.48 | -0.21 | 1.51 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.34

- Top 1% of name-days: -261% of the gross P&L (29% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.43% against 0.63%).
- Against the market: long side 0.52% a year (Sharpe 0.56), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 85%. Raw: long 5.53%, short -4.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.18% | -0.14 | 0.25 |
| mid | 48% | 0.30% | 0.23 | 0.28 |
| high | 81% | 0.51% | 0.52 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | -0.095% | -15.1% | 394 |
| OSUR@2004-01-02 | OSUR | -0.093% | -14.7% | 1129 |
| INCY@2004-01-02 | INCY | -0.089% | -14.1% | 2068 |
| ZIOP@2006-09-22 | ZIOP | 0.070% | 11.1% | 632 |
| LPI@2011-12-15 | LPI | -0.069% | -10.9% | 1447 |
| CVI@2007-10-23 | CVI | -0.068% | -10.8% | 2068 |
| YELP@2012-03-02 | YELP | 0.067% | 10.7% | 2068 |
| CVT@2013-08-09 |  | -0.067% | -10.7% | 275 |
| AVM@2004-01-02 |  | 0.067% | 10.6% | 1843 |
| X@2004-01-02 | X | 0.066% | 10.4% | 2068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00962 | 65.4% | -0.6290% | -10.0% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01180 | -46.8% | 0.5522% | 8.8% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.01071 | -45.4% | 0.4865% | 7.7% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01375 | 33.5% | -0.4604% | -7.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00867 | 50.1% | -0.4342% | -6.9% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01419 | -29.7% | 0.4211% | 6.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00515 | -75.5% | 0.3887% | 6.2% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | -0.00985 | -38.4% | 0.3782% | 6.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00446 | -82.8% | 0.3691% | 5.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00471 | 74.1% | -0.3491% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -2238% of the gross P&L (37% of the absolute contributions); top 10 names: -344%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.11%).
- Against the market: long side 0.46% a year (Sharpe 0.43), short side -0.35% (Sharpe -0.17; positive = its names lagged the market); long share 421%. Raw: long 4.12%, short -4.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -315% | -0.34% | -0.27 | 0.18 |
| mid | 159% | 0.17% | 0.14 | 0.20 |
| high | 255% | 0.28% | 0.28 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVT@2013-08-09 |  | -0.134% | -122.9% | 209 |
| GPAC@2015-10-29 | PRPL | -0.087% | -79.8% | 314 |
| MUR@2004-01-02 | MUR | 0.086% | 79.4% | 1507 |
| OSUR@2004-01-02 | OSUR | -0.085% | -78.1% | 869 |
| LPI@2011-12-15 | LPI | -0.083% | -76.2% | 1029 |
| ESPR@2013-06-26 | ESPR | -0.070% | -64.6% | 1270 |
| CSIQ@2006-11-09 | CSIQ | -0.069% | -63.4% | 1507 |
| KNL@2004-12-14 |  | 0.068% | 62.5% | 1416 |
| ALJ@2005-07-28 |  | -0.067% | -61.5% | 685 |
| PCRX@2011-02-03 | PCRX | 0.066% | 60.7% | 1507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01834 | 65.4% | -1.1995% | -110.3% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01257 | 44.1% | -0.5541% | -51.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00736 | 74.1% | -0.5461% | -50.2% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01305 | 33.5% | -0.4369% | -40.2% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | -0.01072 | 40.3% | -0.4320% | -39.7% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00574 | -60.5% | 0.3478% | 32.0% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | -0.00899 | 38.0% | -0.3414% | -31.4% |  |
| 2013-12-02 | IR@2004-01-02 | IR | -0.01429 | -22.2% | 0.3174% | 29.2% |  |
| 2015-09-10 | SGMO@2004-01-02 | SGMO | -0.01425 | 21.7% | -0.3094% | -28.5% |  |
| 2020-07-15 | NCLH@2013-01-18 | NCLH | -0.01490 | 20.7% | -0.3080% | -28.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.10 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **49,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
