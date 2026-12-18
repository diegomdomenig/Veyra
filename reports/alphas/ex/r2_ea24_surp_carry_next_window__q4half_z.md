# r2_ea24_surp_carry_next_window__q4half_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), halved when the last release was of fiscal Q4 (catalogue variant), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.68 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 18% / 11% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.49 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.06 | -0.31 |
| residual Sharpe after momentum and reversal | 0.68 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.53 |
| rank IC x 100 | -0.02 | 0.05 |
| IC t-stat | -0.23 | 0.81 |
| P&L t-stat, gross, unsmoothed | -0.18 | -1.03 |
| Sharpe, gross, best-net half-life | 0.69 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.68** | 0.14 | -0.04 | 0.15 |
| unsmoothed (h0) | -0.06 | -0.03 | 0.00 | -0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.09 | 0.03 | -0.01 | -0.06 | 0.32 | 0.08 | 0.13 | 0.08 | -0.19 | -0.18 | -0.02 | -0.14 | 0.13 | 0.17 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.06 | -6.60% | 5.77% | 45.8% |
| 2 | -0.74 | -0.32 | -5.49% | 2.91% | 23.1% |
| 5 | -0.76 | -0.27 | -2.91% | 1.69% | 13.4% |
| 10 | -0.38 | 0.17 | -0.83% | 1.01% | 8.0% |
| 20 | 0.16 | 0.60 | 0.29% | 0.61% | 4.9% |
| 40 | 0.31 | 0.68 | 0.54% | 0.46% | 3.6% |
| 60 | 0.34 | 0.69 | 0.60% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | 0.01 | 0.01 | -0.05 | -0.08 | -0.03 | -0.09 | -0.01 | -0.04 | 0.05 | 0.13 | 0.08 | 0.10 | 0.14 | 0.12 | 0.20 | 0.12 | 0.14 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.23 | -0.22 | -0.53 | 0.36 | -0.02 | -0.22 | -0.53 |
| 2014 | -0.02 | 1.47 | 0.99 | -0.53 | -1.23 | 1.47 | 0.99 |
| 2015 | -0.21 | 1.49 | 1.13 | -1.31 | -1.97 | 1.49 | 1.13 |
| 2016 | -0.00 | -1.37 | -1.76 | -0.70 | -1.32 | -1.37 | -1.76 |
| 2017 | -0.05 | 0.49 | 0.16 | -0.80 | -1.48 | 0.49 | 0.16 |
| 2018 | -0.28 | 1.11 | 0.69 | 0.89 | 0.28 | 1.11 | 0.69 |
| 2019 | -0.01 | 0.03 | -0.42 | 2.02 | 1.59 | 0.03 | -0.42 |
| 2020 | 0.18 | 1.24 | 0.94 | -0.72 | -1.31 | 1.24 | 0.94 |
| 2021 | 0.33 | 2.11 | 1.74 | -0.59 | -1.24 | 2.11 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -13% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.18% against 1.21%).
- Against the market: long side 1.47% a year (Sharpe 1.26), short side -0.26% (Sharpe -0.18; positive = its names lagged the market); long share 121%. Raw: long 7.28%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.00% | 0.90 | 0.28 |
| mid | 31% | 0.38% | 0.33 | 0.28 |
| high | -13% | -0.16% | -0.20 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATHN@2007-09-20 |  | -0.095% | -7.9% | 1353 |
| OSUR@2004-01-02 | OSUR | 0.091% | 7.5% | 1177 |
| STMP@2004-01-02 |  | 0.088% | 7.3% | 2022 |
| RFMD@2004-01-02 |  | -0.079% | -6.5% | 263 |
| EQT@2004-01-02 | EQT | 0.063% | 5.2% | 2003 |
| ARRS@2004-01-02 |  | 0.063% | 5.2% | 1391 |
| ALGN@2004-01-02 | ALGN | 0.061% | 5.0% | 2070 |
| CWEI@2004-01-02 |  | -0.059% | -4.9% | 807 |
| APOL@2004-01-02 |  | 0.058% | 4.8% | 852 |
| LPSN@2004-01-02 | LPSN | -0.058% | -4.7% | 2056 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.03425 | 24.1% | -0.8238% | -6.8% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.02211 | -28.2% | -0.6230% | -5.1% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.02009 | 30.7% | -0.6163% | -5.1% |  |
| 2020-03-09 | ACMR@2017-11-03 | ACMR | 0.02785 | -15.7% | -0.4365% | -3.6% |  |
| 2020-03-19 | ACMR@2017-11-03 | ACMR | 0.02078 | 18.8% | 0.3914% | 3.2% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02053 | 18.4% | 0.3777% | 3.1% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01322 | 28.0% | 0.3699% | 3.1% |  |
| 2020-03-23 | ACMR@2017-11-03 | ACMR | 0.01835 | 18.8% | 0.3450% | 2.8% |  |
| 2020-03-17 | ACMR@2017-11-03 | ACMR | 0.02359 | 14.3% | 0.3379% | 2.8% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01135 | 26.2% | 0.2977% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 20% of the gross P&L (34% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -1.59% against -0.68%).
- Against the market: long side -0.30% a year (Sharpe -0.04), short side -0.43% (Sharpe -0.05; positive = its names lagged the market); long share 41%. Raw: long 5.59%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.17% | 0.02 | 0.18 |
| mid | -405% | 2.77% | 0.44 | 0.18 |
| high | 529% | -3.62% | -0.69 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 1.275% | -186.3% | 115 |
| SFIX@2017-11-17 | SFIX | -0.755% | 110.3% | 29 |
| LE@2014-04-07 | LE | 0.730% | -106.6% | 71 |
| ASPS@2009-08-10 | ASPS | -0.580% | 84.7% | 115 |
| METH@2004-01-09 | MEI | -0.549% | 80.2% | 106 |
| FRAN@2011-07-22 | FRAN | 0.544% | -79.5% | 56 |
| CLDR@2017-04-28 | CLDR | 0.516% | -75.4% | 39 |
| VNCE@2013-11-22 | VNCE | -0.484% | 70.6% | 8 |
| PANW@2012-07-20 | PANW | -0.468% | 68.3% | 117 |
| CIEN@2004-01-02 | CIEN | -0.459% | 67.0% | 102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.22745 | -44.5% | 10.1211% | -148.0% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.18283 | -32.8% | -6.0029% | 87.8% |  |
| 2014-12-09 | CONN@2004-01-02 | CONN | -0.11437 | -40.6% | 4.6480% | -68.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.09979 | -40.8% | 4.0708% | -59.5% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.09469 | 39.2% | -3.7159% | 54.3% |  |
| 2017-06-06 | GIII@2004-01-02 | GIII | 0.24122 | 15.2% | 3.6747% | -53.7% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.10735 | -33.8% | 3.6272% | -53.0% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.08052 | -43.5% | -3.5005% | 51.2% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | 0.12576 | -27.7% | -3.4819% | 50.9% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.11175 | 31.1% | 3.4744% | -50.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.02 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **61,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
