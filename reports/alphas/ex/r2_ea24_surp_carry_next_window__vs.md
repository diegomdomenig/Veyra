# r2_ea24_surp_carry_next_window__vs

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), ranked, inverse-volatility sized.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / 19% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.27 | -0.49 |
| residual Sharpe after momentum and reversal | 0.89 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.65 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.39 | 0.89 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.74 |
| Sharpe, gross, best-net half-life | 0.88 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.89** | 0.11 | -0.03 | 0.17 |
| unsmoothed (h0) | -0.27 | -0.18 | 0.00 | -0.32 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.11 | 0.06 | -0.01 | -0.06 | 0.34 | 0.09 | 0.14 | 0.12 | -0.20 | -0.18 | -0.01 | -0.14 | 0.14 | 0.19 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.27 | -8.53% | 5.76% | 45.8% |
| 2 | -0.81 | -0.29 | -4.81% | 2.93% | 23.2% |
| 5 | -0.70 | -0.07 | -2.11% | 1.71% | 13.5% |
| 10 | -0.50 | 0.31 | -0.77% | 1.03% | 8.2% |
| 20 | 0.06 | 0.73 | 0.08% | 0.64% | 5.1% |
| 40 | 0.29 | 0.85 | 0.36% | 0.49% | 3.9% |
| 60 | 0.37 | 0.88 | 0.46% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.07 | 0.07 | 0.00 | -0.00 | 0.02 | -0.02 | 0.03 | 0.01 | 0.11 | 0.15 | 0.11 | 0.12 | 0.15 | 0.16 | 0.18 | 0.13 | 0.16 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.11 | 0.06 | -0.42 | 0.29 | -0.17 | 0.06 | -0.42 |
| 2014 | -0.02 | 1.80 | 1.06 | -0.08 | -0.94 | 1.80 | 1.06 |
| 2015 | -0.07 | 1.42 | 0.85 | -1.44 | -2.21 | 1.42 | 0.85 |
| 2016 | -0.08 | -1.24 | -1.80 | -0.46 | -1.20 | -1.24 | -1.80 |
| 2017 | 0.20 | 0.98 | 0.43 | -1.75 | -2.46 | 0.98 | 0.43 |
| 2018 | -0.04 | 1.06 | 0.46 | 0.56 | -0.20 | 1.06 | 0.46 |
| 2019 | -0.06 | 0.46 | -0.19 | 1.77 | 1.16 | 0.46 | -0.19 |
| 2020 | 0.19 | 0.86 | 0.41 | -1.01 | -1.51 | 0.86 | 0.41 |
| 2021 | 0.08 | 2.84 | 2.36 | -0.28 | -0.92 | 2.84 | 2.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.04% against 1.10%).
- Against the market: long side 1.20% a year (Sharpe 0.86), short side -0.12% (Sharpe -0.10; positive = its names lagged the market); long share 111%. Raw: long 7.02%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.73% | 0.98 | 0.26 |
| mid | 31% | 0.34% | 0.42 | 0.27 |
| high | 3% | 0.03% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.065% | 5.9% | 2070 |
| STMP@2004-01-02 |  | 0.054% | 4.9% | 2022 |
| OSUR@2004-01-02 | OSUR | 0.054% | 4.9% | 1177 |
| APOL@2004-01-02 |  | 0.044% | 4.0% | 852 |
| ATHN@2007-09-20 |  | -0.041% | -3.8% | 1353 |
| AGS@2018-01-26 | AGS | 0.037% | 3.3% | 234 |
| NVDA@2004-01-02 | NVDA | 0.036% | 3.3% | 2054 |
| LPSN@2004-01-02 | LPSN | -0.036% | -3.3% | 2056 |
| SYK@2004-01-02 | SYK | -0.035% | -3.2% | 2070 |
| EQT@2004-01-02 | EQT | 0.035% | 3.2% | 2003 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01398 | 26.2% | 0.3667% | 3.3% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.01366 | 24.1% | -0.3286% | -3.0% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01095 | 28.0% | 0.3065% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2409% | 2.2% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.00850 | -28.2% | -0.2395% | -2.2% |  |
| 2018-11-06 | MBUU@2014-01-31 | MBUU | 0.01409 | 16.5% | 0.2326% | 2.1% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.01163 | 18.4% | 0.2140% | 2.0% |  |
| 2015-11-06 | BLDR@2005-06-22 | BLDR | 0.00843 | 23.9% | 0.2013% | 1.8% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.00695 | 27.9% | -0.1937% | -1.8% |  |
| 2013-10-11 | PHC@2004-01-02 | RNST | -0.07426 | 2.6% | -0.1917% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 111% of the gross P&L (32% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -2.99% against -2.62%).
- Against the market: long side -2.22% a year (Sharpe -0.33), short side -0.44% (Sharpe -0.06; positive = its names lagged the market); long share 83%. Raw: long 3.67%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | 0.48% | 0.07 | 0.17 |
| mid | -9% | 0.23% | 0.04 | 0.18 |
| high | 127% | -3.34% | -0.67 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 0.818% | -31.2% | 115 |
| CIEN@2004-01-02 | CIEN | -0.702% | 26.8% | 102 |
| LE@2014-04-07 | LE | 0.696% | -26.5% | 71 |
| VNCE@2013-11-22 | VNCE | -0.642% | 24.5% | 8 |
| METH@2004-01-09 | MEI | -0.559% | 21.3% | 106 |
| SFIX@2017-11-17 | SFIX | -0.518% | 19.8% | 29 |
| PANW@2012-07-20 | PANW | -0.506% | 19.3% | 117 |
| PVH@2004-01-02 | PVH | 0.465% | -17.7% | 117 |
| GME@2004-01-02 | GME | 0.448% | -17.1% | 115 |
| SPLK@2012-04-19 | SPLK | -0.393% | 15.0% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.12892 | -44.5% | 5.7369% | -21.9% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.13987 | -32.8% | -4.5925% | 17.5% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.10064 | -43.5% | -4.3751% | 16.7% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.10448 | -38.1% | 3.9778% | -15.2% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | -0.13987 | 26.8% | -3.7463% | 14.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.05983 | 60.2% | 3.6027% | -13.8% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.17423 | 19.5% | 3.3991% | -13.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.07647 | -40.8% | 3.1197% | -11.9% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | 0.07949 | -38.5% | -3.0623% | 11.7% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.08396 | 36.4% | -3.0596% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.13 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **61,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
