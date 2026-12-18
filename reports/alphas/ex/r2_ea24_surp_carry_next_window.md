# r2_ea24_surp_carry_next_window

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 16% / 8% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.52 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.13 | -0.33 |
| residual Sharpe after momentum and reversal | 0.75 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.56 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.39 | 0.89 |
| P&L t-stat, gross, unsmoothed | -0.42 | -1.16 |
| Sharpe, gross, best-net half-life | 0.73 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.75** | 0.12 | -0.05 | 0.14 |
| unsmoothed (h0) | -0.13 | -0.05 | -0.01 | -0.29 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | -0.14 | 0.06 | -0.02 | -0.07 | 0.30 | 0.12 | 0.12 | 0.11 | -0.18 | -0.17 | 0.01 | -0.12 | 0.12 | 0.18 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.13 | -7.20% | 5.70% | 45.2% |
| 2 | -0.76 | -0.33 | -5.38% | 2.87% | 22.8% |
| 5 | -0.71 | -0.16 | -2.40% | 1.66% | 13.2% |
| 10 | -0.43 | 0.22 | -0.79% | 0.99% | 7.9% |
| 20 | 0.14 | 0.65 | 0.21% | 0.60% | 4.8% |
| 40 | 0.31 | 0.73 | 0.47% | 0.45% | 3.6% |
| 60 | 0.35 | 0.73 | 0.54% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.07 | 0.07 | 0.00 | -0.00 | 0.02 | -0.02 | 0.03 | 0.01 | 0.11 | 0.15 | 0.11 | 0.12 | 0.15 | 0.16 | 0.18 | 0.13 | 0.16 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.11 | 0.30 | -0.10 | 0.22 | -0.17 | 0.30 | -0.10 |
| 2014 | -0.02 | 2.16 | 1.60 | -0.20 | -0.96 | 2.16 | 1.60 |
| 2015 | -0.07 | 1.26 | 0.83 | -1.56 | -2.19 | 1.26 | 0.83 |
| 2016 | -0.08 | -1.56 | -1.98 | -0.68 | -1.38 | -1.56 | -1.98 |
| 2017 | 0.20 | 0.53 | 0.15 | -1.01 | -1.67 | 0.53 | 0.15 |
| 2018 | -0.04 | 1.28 | 0.83 | 0.77 | 0.07 | 1.28 | 0.83 |
| 2019 | -0.06 | -0.21 | -0.70 | 2.05 | 1.52 | -0.21 | -0.70 |
| 2020 | 0.19 | 0.91 | 0.56 | -0.57 | -1.07 | 0.91 | 0.56 |
| 2021 | 0.08 | 2.37 | 2.01 | -0.36 | -0.96 | 2.37 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -18% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.11% against 1.15%).
- Against the market: long side 1.30% a year (Sharpe 1.28), short side -0.15% (Sharpe -0.14; positive = its names lagged the market); long share 113%. Raw: long 7.11%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.87% | 0.89 | 0.27 |
| mid | 33% | 0.38% | 0.37 | 0.28 |
| high | -9% | -0.10% | -0.14 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.077% | 6.6% | 2022 |
| ALGN@2004-01-02 | ALGN | 0.073% | 6.3% | 2070 |
| OSUR@2004-01-02 | OSUR | 0.071% | 6.2% | 1177 |
| APOL@2004-01-02 |  | 0.058% | 5.0% | 852 |
| LPSN@2004-01-02 | LPSN | -0.052% | -4.5% | 2056 |
| EQT@2004-01-02 | EQT | 0.051% | 4.4% | 2003 |
| ATHN@2007-09-20 |  | -0.050% | -4.3% | 1353 |
| IMMU@2004-01-02 |  | -0.047% | -4.1% | 885 |
| AMD@2004-01-02 | AMD | -0.044% | -3.8% | 1380 |
| NVAX@2004-01-02 | NVAX | -0.043% | -3.7% | 917 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01636 | 30.7% | -0.5018% | -4.4% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01696 | 26.2% | 0.4451% | 3.9% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01564 | -28.2% | -0.4407% | -3.8% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.01785 | 24.1% | -0.4293% | -3.7% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01378 | 28.0% | 0.3856% | 3.4% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02020 | 18.4% | 0.3717% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 230.9% | 0.3412% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00173 | 193.5% | 0.3352% | 2.9% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01226 | 26.4% | 0.3237% | 2.8% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01068 | 27.9% | -0.2978% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 67% of the gross P&L (32% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.91% against -1.37%).
- Against the market: long side -2.05% a year (Sharpe -0.27), short side 0.65% (Sharpe 0.08; positive = its names lagged the market); long share 146%. Raw: long 3.83%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.30% | 0.04 | 0.18 |
| mid | -141% | 1.93% | 0.32 | 0.18 |
| high | 263% | -3.60% | -0.70 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.975% | -71.4% | 71 |
| VNCE@2013-11-22 | VNCE | -0.907% | 66.3% | 8 |
| BGG@2004-01-02 | BGG | 0.803% | -58.8% | 115 |
| SFIX@2017-11-17 | SFIX | -0.767% | 56.1% | 29 |
| CIEN@2004-01-02 | CIEN | -0.611% | 44.7% | 102 |
| CLDR@2017-04-28 | CLDR | 0.554% | -40.6% | 39 |
| METH@2004-01-09 | MEI | -0.546% | 40.0% | 106 |
| MDB@2017-10-19 | MDB | 0.480% | -35.1% | 53 |
| PVH@2004-01-02 | PVH | 0.465% | -34.0% | 117 |
| PANW@2012-07-20 | PANW | -0.458% | 33.5% | 117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.15218 | -43.5% | -6.6157% | 48.5% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.13315 | -44.5% | 5.9250% | -43.4% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.11016 | -40.8% | 4.4940% | -32.9% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.13570 | -32.8% | -4.4555% | 32.6% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.11624 | -38.1% | 4.4257% | -32.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.07074 | 60.2% | 4.2601% | -31.2% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.09222 | 39.2% | -3.6189% | 26.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.05051 | 69.1% | -3.4908% | 25.6% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.17620 | 19.5% | 3.4375% | -25.2% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.09425 | 36.4% | -3.4346% | 25.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.13 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **61,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
