# r2_ea19_streak_break__miss

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; the broken beat runs only (the miss side); held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.28 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.24 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -254% / 29% / -33% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.09% |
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
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.16 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 0.66 | 0.53 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.15 |
| Sharpe, gross, best-net half-life | 0.34 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.34 | **0.28** | 0.08 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.06 | -0.03 | 0.04 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | 0.11 | -0.05 | 0.01 | -0.02 | 0.18 | -0.02 | -0.01 | 0.04 | -0.03 | -0.06 | -0.11 | -0.03 | 0.00 | 0.06 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.06 | -0.96% | 0.92% | 7.3% |
| 2 | -0.42 | 0.06 | -0.74% | 0.69% | 5.5% |
| 5 | -0.27 | 0.17 | -0.48% | 0.61% | 4.8% |
| 10 | -0.12 | 0.24 | -0.23% | 0.50% | 4.0% |
| 20 | 0.03 | 0.34 | 0.06% | 0.36% | 2.9% |
| 40 | -0.03 | 0.29 | -0.04% | 0.31% | 2.5% |
| 60 | -0.15 | 0.17 | -0.23% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.19 | 0.29 | 0.28 | 0.31 | 0.23 | 0.21 | 0.32 | 0.33 | 0.34 | 0.32 | 0.28 | 0.31 | 0.32 | 0.22 | 0.24 | 0.27 | 0.24 | 0.28 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.28 | -0.04 | -0.29 | 0.35 | -0.03 | -0.04 | -0.29 |
| 2014 | -0.28 | -1.00 | -1.41 | -0.56 | -1.29 | -1.00 | -1.41 |
| 2015 | -0.57 | 0.02 | -0.30 | 1.00 | 0.27 | 0.02 | -0.30 |
| 2016 | -0.05 | -0.11 | -0.46 | -0.26 | -0.92 | -0.11 | -0.46 |
| 2017 | 0.51 | -0.06 | -0.46 | -0.77 | -1.52 | -0.06 | -0.46 |
| 2018 | 0.64 | 1.42 | 1.11 | 0.66 | -0.09 | 1.42 | 1.11 |
| 2019 | 0.26 | -0.20 | -0.57 | 0.35 | -0.52 | -0.20 | -0.57 |
| 2020 | 0.20 | 0.80 | 0.50 | -0.23 | -0.69 | 0.80 | 0.50 |
| 2021 | 0.26 | 1.52 | 1.22 | 0.50 | -0.20 | 1.52 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.34

- Top 1% of name-days: -254% of the gross P&L (29% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.43% against 0.63%).
- Against the market: long side 0.53% a year (Sharpe 0.57), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 86%. Raw: long 5.53%, short -4.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.18% | -0.14 | 0.25 |
| mid | 48% | 0.30% | 0.23 | 0.28 |
| high | 80% | 0.50% | 0.52 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | -0.095% | -15.1% | 394 |
| OSUR@2004-01-02 | OSUR | -0.094% | -15.0% | 1129 |
| INCY@2004-01-02 | INCY | -0.089% | -14.1% | 2068 |
| ZIOP@2006-09-22 | ZIOP | 0.071% | 11.3% | 632 |
| CVT@2013-08-09 |  | -0.067% | -10.7% | 275 |
| CVI@2007-10-23 | CVI | -0.067% | -10.7% | 2068 |
| AVM@2004-01-02 |  | 0.067% | 10.7% | 1843 |
| LPI@2011-12-15 | LPI | -0.067% | -10.7% | 1447 |
| YELP@2012-03-02 | YELP | 0.067% | 10.6% | 2068 |
| X@2004-01-02 | X | 0.067% | 10.6% | 2068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00962 | 65.4% | -0.6289% | -10.0% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01157 | -46.8% | 0.5417% | 8.6% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.01042 | -45.4% | 0.4735% | 7.6% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01370 | 33.5% | -0.4588% | -7.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00857 | 50.1% | -0.4290% | -6.8% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01417 | -29.7% | 0.4205% | 6.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00508 | -75.5% | 0.3837% | 6.1% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | -0.00982 | -38.4% | 0.3770% | 6.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00444 | -82.8% | 0.3676% | 5.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00487 | 74.1% | -0.3608% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -2265% of the gross P&L (37% of the absolute contributions); top 10 names: -348%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.11%).
- Against the market: long side 0.47% a year (Sharpe 0.44), short side -0.36% (Sharpe -0.18; positive = its names lagged the market); long share 430%. Raw: long 4.13%, short -4.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -317% | -0.34% | -0.27 | 0.18 |
| mid | 158% | 0.17% | 0.14 | 0.20 |
| high | 259% | 0.28% | 0.29 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVT@2013-08-09 |  | -0.134% | -123.6% | 209 |
| OSUR@2004-01-02 | OSUR | -0.087% | -80.5% | 869 |
| GPAC@2015-10-29 | PRPL | -0.087% | -80.3% | 314 |
| MUR@2004-01-02 | MUR | 0.085% | 78.3% | 1507 |
| LPI@2011-12-15 | LPI | -0.080% | -74.3% | 1029 |
| ESPR@2013-06-26 | ESPR | -0.072% | -66.8% | 1270 |
| CSIQ@2006-11-09 | CSIQ | -0.069% | -63.5% | 1507 |
| KNL@2004-12-14 |  | 0.067% | 61.7% | 1416 |
| PCRX@2011-02-03 | PCRX | 0.067% | 61.5% | 1507 |
| ALJ@2005-07-28 |  | -0.066% | -60.6% | 685 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01834 | 65.4% | -1.1993% | -111.0% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01287 | 44.1% | -0.5672% | -52.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00762 | 74.1% | -0.5646% | -52.3% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01299 | 33.5% | -0.4351% | -40.3% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | -0.01077 | 40.3% | -0.4341% | -40.2% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00590 | -60.5% | 0.3571% | 33.0% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | -0.00885 | 38.0% | -0.3362% | -31.1% |  |
| 2013-12-02 | IR@2004-01-02 | IR | -0.01413 | -22.2% | 0.3139% | 29.0% |  |
| 2020-07-15 | NCLH@2013-01-18 | NCLH | -0.01486 | 20.7% | -0.3073% | -28.4% |  |
| 2021-06-07 | USCR@2011-02-01 | USCR | -0.01039 | 29.3% | -0.3041% | -28.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.11 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **48,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
