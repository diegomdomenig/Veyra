# r2_ea24_surp_carry_next_window__uz_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA2's UZ in W(3), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.22 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.16 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 21% / 71% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.20 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.15 | -0.35 |
| residual Sharpe after momentum and reversal | 0.22 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.17 |
| rank IC x 100 | -0.07 | -0.02 |
| IC t-stat | -1.11 | -0.32 |
| P&L t-stat, gross, unsmoothed | -0.43 | -1.06 |
| Sharpe, gross, best-net half-life | 0.19 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.21 |
| best-net half-life | 40 | 20 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.23 | **0.22** | 0.09 | -0.05 | 0.07 |
| unsmoothed (h0) | -0.15 | -0.14 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.04 | -0.02 | -0.02 | -0.05 | 0.24 | 0.08 | -0.04 | 0.08 | -0.08 | -0.07 | -0.02 | -0.03 | 0.06 | 0.10 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.15 | -7.38% | 5.76% | 45.7% |
| 2 | -0.72 | -0.30 | -5.24% | 2.90% | 23.0% |
| 5 | -0.78 | -0.27 | -2.85% | 1.68% | 13.4% |
| 10 | -0.56 | 0.02 | -1.17% | 1.01% | 8.0% |
| 20 | -0.24 | 0.23 | -0.43% | 0.62% | 4.9% |
| 40 | -0.23 | 0.19 | -0.37% | 0.47% | 3.7% |
| 60 | -0.24 | 0.15 | -0.39% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.03 | 0.02 | 0.04 | 0.01 | 0.03 | -0.08 | -0.08 | -0.03 | -0.05 | 0.03 | 0.04 | 0.04 | 0.07 | 0.08 | 0.12 | 0.12 | 0.05 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.25 | -0.75 | -1.12 | -0.67 | -1.14 | -0.63 | -1.00 |
| 2014 | -0.04 | -0.28 | -0.88 | -1.79 | -2.64 | 0.14 | -0.42 |
| 2015 | -0.25 | -0.77 | -1.29 | -1.25 | -1.94 | -0.71 | -1.17 |
| 2016 | -0.09 | -1.40 | -1.96 | -1.46 | -2.11 | -1.64 | -2.14 |
| 2017 | -0.05 | 0.19 | -0.34 | -0.42 | -1.18 | 0.48 | 0.05 |
| 2018 | -0.46 | -0.32 | -0.89 | 0.35 | -0.31 | -0.41 | -0.91 |
| 2019 | 0.11 | 0.51 | -0.02 | 2.35 | 1.90 | 0.22 | -0.25 |
| 2020 | 0.16 | 1.80 | 1.41 | -0.36 | -0.94 | 1.58 | 1.23 |
| 2021 | 0.07 | 1.91 | 1.40 | -0.04 | -0.69 | 1.61 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.23

- Top 1% of name-days: 63% of the gross P&L (21% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.27% against 0.40%).
- Against the market: long side 1.03% a year (Sharpe 0.80), short side -0.66% (Sharpe -0.41; positive = its names lagged the market); long share 277%. Raw: long 6.84%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 0.58% | 0.52 | 0.28 |
| mid | 43% | 0.17% | 0.16 | 0.28 |
| high | -90% | -0.36% | -0.43 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATHN@2007-09-20 |  | -0.101% | -25.6% | 1353 |
| ADPT@2014-06-25 | ADPT | 0.091% | 22.9% | 179 |
| EQT@2004-01-02 | EQT | 0.090% | 22.6% | 2003 |
| OSUR@2004-01-02 | OSUR | 0.079% | 20.0% | 1177 |
| CWEI@2004-01-02 |  | -0.078% | -19.7% | 807 |
| WLL@2004-01-02 | WLL | 0.072% | 18.2% | 1538 |
| TUP@2004-01-02 | TUP | 0.067% | 16.8% | 1833 |
| MYGN@2004-01-02 | MYGN | 0.063% | 15.9% | 1995 |
| RDEN@2004-01-02 | RDEN | 0.059% | 15.0% | 570 |
| LPSN@2004-01-02 | LPSN | -0.059% | -14.8% | 2056 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.03911 | 24.1% | -0.9407% | -23.8% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01553 | -28.2% | -0.4376% | -11.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00861 | -50.5% | 0.4346% | 11.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00667 | -57.4% | 0.3831% | 9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00243 | 151.2% | -0.3670% | -9.3% |  |
| 2017-03-14 | ADPT@2014-06-25 | ADPT | -0.00864 | -36.2% | 0.3129% | 7.9% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01150 | 26.2% | 0.3017% | 7.6% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.00963 | 30.7% | -0.2954% | -7.5% |  |
| 2020-03-13 | OSUR@2004-01-02 | OSUR | 0.00833 | 35.4% | 0.2945% | 7.4% |  |
| 2020-02-25 | TUP@2004-01-02 | TUP | -0.00642 | -45.6% | 0.2931% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -3% of the gross P&L (34% of the absolute contributions); top 10 names: -75%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -2.49% against -1.49%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side -1.53% (Sharpe -0.17; positive = its names lagged the market); long share -0%. Raw: long 5.90%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.04% | 0.00 | 0.18 |
| mid | -102% | 1.52% | 0.23 | 0.18 |
| high | 205% | -3.04% | -0.57 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 1.037% | -69.8% | 115 |
| CLDR@2017-04-28 | CLDR | 0.957% | -64.4% | 39 |
| GES@2004-01-02 | GES | 0.865% | -58.2% | 103 |
| FRAN@2011-07-22 | FRAN | 0.701% | -47.2% | 56 |
| SFIX@2017-11-17 | SFIX | -0.692% | 46.6% | 29 |
| CIEN@2004-01-02 | CIEN | -0.608% | 40.9% | 102 |
| ASPS@2009-08-10 | ASPS | -0.570% | 38.4% | 115 |
| AIR@2004-01-02 | AIR | -0.570% | 38.3% | 58 |
| METH@2004-01-09 | MEI | -0.498% | 33.5% | 106 |
| FINL@2004-01-02 | FINL | 0.487% | -32.8% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.06717 | 124.5% | 8.3619% | -56.4% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.17758 | -44.5% | 7.9019% | -53.3% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.18701 | -40.8% | 7.6292% | -51.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.08569 | 69.1% | -5.9225% | 39.9% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.15955 | -32.8% | -5.2385% | 35.3% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.12313 | 39.2% | -4.8318% | 32.6% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.11188 | 36.4% | -4.0770% | 27.5% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.11982 | 31.1% | 3.7252% | -25.1% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.15860 | -23.2% | -3.6741% | 24.8% |  |
| 2021-12-08 | SFIX@2017-11-17 | SFIX | 0.14470 | -23.9% | -3.4595% | 23.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.08 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **61,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
