# r2_ea24_surp_carry_next_window__rz

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA4's revenue surprise RZ in W(3), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 16% / 8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.45 |
| residual Sharpe after momentum and reversal | 0.40 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.55 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.79 | 1.44 |
| P&L t-stat, gross, unsmoothed | -0.92 | -1.58 |
| Sharpe, gross, best-net half-life | 0.53 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.40** | 0.30 | -0.01 | 0.42 |
| unsmoothed (h0) | -0.29 | -0.18 | 0.21 | -0.50 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.12 | 0.06 | -0.07 | 0.04 | 0.58 | 0.01 | 0.36 | 0.09 | -0.36 | -0.30 | -0.21 | -0.23 | 0.38 | 0.46 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.29 | -8.61% | 5.68% | 45.0% |
| 2 | -1.07 | -0.60 | -6.85% | 2.83% | 22.4% |
| 5 | -0.83 | -0.28 | -2.75% | 1.64% | 13.0% |
| 10 | -0.42 | 0.11 | -0.92% | 0.97% | 7.7% |
| 20 | -0.02 | 0.37 | -0.04% | 0.60% | 4.8% |
| 40 | 0.17 | 0.49 | 0.35% | 0.45% | 3.6% |
| 60 | 0.24 | 0.53 | 0.51% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.06 | -0.09 | -0.15 | -0.14 | -0.10 | -0.05 | -0.05 | 0.06 | 0.05 | 0.18 | 0.29 | 0.24 | 0.22 | 0.20 | 0.18 | 0.13 | 0.16 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.23 | 0.18 | -0.06 | 0.86 | 0.42 | 0.18 | -0.06 |
| 2014 | 0.44 | 1.63 | 1.09 | 0.69 | -0.19 | 1.63 | 1.09 |
| 2015 | 0.04 | 0.71 | 0.37 | -0.52 | -1.20 | 0.71 | 0.37 |
| 2016 | -0.06 | -2.41 | -2.75 | -1.16 | -1.99 | -2.41 | -2.75 |
| 2017 | 0.23 | 1.84 | 1.47 | 0.41 | -0.26 | 1.84 | 1.47 |
| 2018 | -0.09 | 1.28 | 0.95 | 1.33 | 0.63 | 1.28 | 0.95 |
| 2019 | -0.13 | -0.37 | -0.72 | -0.09 | -0.82 | -0.37 | -0.72 |
| 2020 | 0.04 | 0.87 | 0.66 | -1.89 | -2.31 | 0.87 | 0.66 |
| 2021 | 0.00 | 1.58 | 1.28 | -0.55 | -1.34 | 1.58 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -35% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.20% against 1.12%).
- Against the market: long side 1.07% a year (Sharpe 0.83), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 6.89%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.07 | 0.27 |
| mid | 42% | 0.47% | 0.42 | 0.27 |
| high | 52% | 0.58% | 0.62 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.080% | 7.2% | 2022 |
| IMMU@2004-01-02 |  | -0.069% | -6.2% | 885 |
| ALGN@2004-01-02 | ALGN | 0.069% | 6.1% | 2070 |
| RCAP@2013-06-05 | RCAP | -0.067% | -6.0% | 218 |
| ARWR@2004-09-03 | ARWR | -0.062% | -5.5% | 1304 |
| CELH@2017-05-24 | CELH | 0.057% | 5.1% | 293 |
| APOL@2004-01-02 |  | -0.055% | -4.9% | 852 |
| HUBS@2014-10-09 | HUBS | 0.052% | 4.6% | 1429 |
| RPD@2015-07-17 | RPD | 0.045% | 4.1% | 861 |
| TRHC@2016-09-29 | TRHC | 0.045% | 4.0% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01587 | 26.2% | 0.4163% | 3.7% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | -0.01486 | 28.0% | -0.4158% | -3.7% |  |
| 2013-10-18 | CMG@2006-01-26 | CMG | 0.02402 | 16.1% | 0.3866% | 3.5% |  |
| 2013-10-25 | AMHC@2004-01-02 | HWAY | -0.01130 | -31.0% | 0.3504% | 3.1% |  |
| 2019-08-06 | WKHS@2016-01-07 | WKHS | -0.01656 | -20.6% | 0.3403% | 3.1% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.01434 | 21.5% | 0.3080% | 2.8% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | 0.01605 | -19.1% | -0.3072% | -2.8% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01057 | 26.4% | 0.2793% | 2.5% |  |
| 2013-10-11 | PNFP@2004-01-02 | PNFP | -0.08030 | 3.5% | -0.2791% | -2.5% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | -0.01687 | -16.2% | 0.2733% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 148% of the gross P&L (31% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -1.80% against -2.79%).
- Against the market: long side -1.27% a year (Sharpe -0.18), short side -1.57% (Sharpe -0.19; positive = its names lagged the market); long share 45%. Raw: long 4.51%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | 0.41% | 0.06 | 0.18 |
| mid | 35% | -0.98% | -0.15 | 0.18 |
| high | 80% | -2.23% | -0.44 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.974% | 34.9% | 107 |
| CONN@2004-01-02 | CONN | -0.741% | 26.5% | 55 |
| LE@2014-04-07 | LE | 0.622% | -22.3% | 76 |
| COUP@2016-10-06 | COUP | -0.463% | 16.6% | 73 |
| JWN@2004-01-02 | JWN | -0.420% | 15.0% | 144 |
| FIVE@2012-07-19 | FIVE | -0.397% | 14.2% | 103 |
| ASPS@2009-08-10 | ASPS | -0.391% | 14.0% | 115 |
| GME@2004-01-02 | GME | 0.383% | -13.7% | 115 |
| TRMR@2013-06-27 | TLRA | 0.377% | -13.5% | 14 |
| ZAGG@2009-11-10 | ZAGG | -0.361% | 12.9% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.06784 | 124.5% | -8.4450% | 30.3% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.14658 | -43.5% | -6.3723% | 22.8% |  |
| 2015-06-05 | VNCE@2013-11-22 | VNCE | -0.17574 | -19.7% | 3.4618% | -12.4% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.08081 | -41.1% | 3.3215% | -11.9% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.07920 | -38.1% | 3.0153% | -10.8% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.08953 | -33.4% | -2.9917% | 10.7% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.06862 | -42.2% | -2.8975% | 10.4% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | 0.10234 | -27.7% | -2.8334% | 10.2% |  |
| 2018-12-19 | WGO@2004-01-02 | WGO | 0.20607 | 13.6% | 2.7978% | -10.0% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.04730 | -54.4% | -2.5737% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **61,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
