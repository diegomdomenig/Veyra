# r2_ea24_surp_carry_next_window__pre_x4

EA24: the latest release's SZ (own scale) held from X - 12 to X - 4 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date (fewer early reactions inside the window); ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.56 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.51 |
| residual Sharpe after momentum and reversal | 0.53 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.54 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 2.45 | 3.43 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.75 |
| Sharpe, gross, best-net half-life | 0.54 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.53** | 0.12 | -0.05 | 0.14 |
| unsmoothed (h0) | 0.36 | 0.30 | 0.09 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.13 | 0.07 | -0.01 | -0.07 | 0.30 | 0.12 | 0.11 | 0.11 | -0.17 | -0.15 | 0.00 | -0.09 | 0.11 | 0.17 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.36 | -3.63% | 4.99% | 39.6% |
| 2 | -0.26 | 0.38 | -1.17% | 2.67% | 21.2% |
| 5 | -0.46 | 0.17 | -1.16% | 1.39% | 11.0% |
| 10 | -0.32 | 0.34 | -0.52% | 0.86% | 6.8% |
| 20 | -0.13 | 0.43 | -0.19% | 0.60% | 4.8% |
| 40 | 0.05 | 0.50 | 0.07% | 0.46% | 3.6% |
| 60 | 0.13 | 0.54 | 0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.08 | 0.11 | 0.12 | 0.11 | 0.03 | 0.07 | 0.03 | 0.03 | 0.01 | 0.00 | 0.02 | 0.11 | 0.08 | 0.11 | 0.12 | 0.15 | 0.15 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.07 | -0.99 | -1.22 | 0.24 | -0.76 | -0.99 | -1.22 |
| 2014 | 0.15 | 1.60 | 0.97 | 1.37 | -0.31 | 1.60 | 0.97 |
| 2015 | 0.29 | 1.73 | 1.25 | 1.22 | -0.30 | 1.73 | 1.25 |
| 2016 | 0.05 | -1.38 | -1.82 | 0.05 | -1.48 | -1.38 | -1.82 |
| 2017 | 0.35 | 0.96 | 0.49 | 0.90 | -0.60 | 0.96 | 0.49 |
| 2018 | 0.03 | 1.15 | 0.64 | -0.02 | -1.25 | 1.15 | 0.64 |
| 2019 | -0.15 | -0.85 | -1.37 | -0.84 | -2.07 | -0.85 | -1.37 |
| 2020 | -0.01 | 0.76 | 0.33 | -0.59 | -1.68 | 0.76 | 0.33 |
| 2021 | 0.41 | 2.61 | 2.24 | 1.49 | 0.38 | 2.61 | 2.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -47% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.74% against 0.80%).
- Against the market: long side 0.85% a year (Sharpe 0.81), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 6.71%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.55% | 0.63 | 0.27 |
| mid | 53% | 0.43% | 0.47 | 0.28 |
| high | -21% | -0.17% | -0.19 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | -0.166% | -20.7% | 1483 |
| STMP@2004-01-02 |  | 0.067% | 8.3% | 2031 |
| GPN@2004-01-02 | GPN | -0.055% | -6.8% | 2093 |
| CPE@2004-01-02 | CPE | 0.053% | 6.6% | 1409 |
| AGEN@2004-01-02 | AGEN | 0.045% | 5.6% | 78 |
| TIBX@2004-01-02 |  | 0.040% | 5.0% | 331 |
| LPSN@2004-01-02 | LPSN | -0.040% | -4.9% | 2065 |
| TSLA@2010-06-29 | TSLA | -0.038% | -4.8% | 2066 |
| WAL@2005-06-30 | WAL | 0.037% | 4.6% | 2078 |
| SM@2004-01-02 | SM | 0.036% | 4.5% | 1784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-24 | RHAT@2004-01-02 | RHT | 0.13713 | -11.7% | -1.6063% | -20.0% |  |
| 2013-09-18 | PKE@2004-01-02 | PKE | -0.13649 | 5.2% | -0.7120% | -8.9% |  |
| 2013-09-25 | CMTL@2004-01-02 | CMTL | 0.13856 | 2.4% | 0.3292% | 4.1% |  |
| 2013-09-26 | TIBX@2004-01-02 | TIBX | 0.12485 | 2.6% | 0.3211% | 4.0% |  |
| 2013-09-25 | AIR@2004-01-02 | AIR | 0.03428 | -9.3% | -0.3173% | -3.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00162 | 193.5% | 0.3129% | 3.9% |  |
| 2013-09-12 | PKE@2004-01-02 | PKE | -0.13480 | -2.1% | 0.2844% | 3.5% |  |
| 2013-09-20 | PKE@2004-01-02 | PKE | -0.13834 | 1.9% | -0.2608% | -3.2% |  |
| 2013-09-19 | CAG@2004-01-02 | CAG | 0.06278 | -4.0% | -0.2486% | -3.1% |  |
| 2013-09-18 | ADBE@2004-01-02 | ADBE | 0.02578 | 9.2% | 0.2377% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 21% of the gross P&L (29% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.45% against 1.54%).
- Against the market: long side 0.72% a year (Sharpe 0.19), short side 0.82% (Sharpe 0.20; positive = its names lagged the market); long share 47%. Raw: long 5.04%, short -3.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.86% | 0.29 | 0.24 |
| mid | -16% | -0.25% | -0.09 | 0.24 |
| high | 60% | 0.93% | 0.33 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAIC@2013-09-30 | SAIC | 0.537% | 34.9% | 224 |
| PLAY@2014-10-10 | PLAY | 0.338% | 22.0% | 89 |
| ATU@2004-01-02 | EPAC | -0.333% | -21.6% | 130 |
| GME@2004-01-02 | GME | -0.312% | -20.3% | 238 |
| PLCE@2004-01-02 | PLCE | 0.285% | 18.5% | 234 |
| SCS@2004-01-02 | SCS | -0.269% | -17.5% | 165 |
| DBRN@2004-01-02 | ASNA | -0.256% | -16.7% | 82 |
| CAG@2004-01-02 | CAG | 0.243% | 15.8% | 227 |
| BLI@2004-01-02 | BIG | -0.243% | -15.8% | 275 |
| SFIX@2017-11-17 | SFIX | -0.243% | -15.8% | 75 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | CMN@2004-01-02 | CMD | -0.12319 | -15.9% | 1.9640% | 12.8% |  |
| 2015-09-01 | SAIC@2013-09-30 | SAIC | -0.11784 | -13.0% | 1.5294% | 10.0% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04415 | -33.0% | -1.4583% | -9.5% |  |
| 2020-03-16 | SAIC@2013-09-30 | SAIC | -0.08755 | -16.6% | 1.4505% | 9.4% |  |
| 2021-06-02 | GME@2004-01-02 | GME | -0.10684 | 13.3% | -1.4253% | -9.3% |  |
| 2020-03-26 | WTFC@2004-01-02 | WTFC | -0.11945 | 11.3% | -1.3485% | -8.8% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | -0.02904 | -45.7% | 1.3282% | 8.6% |  |
| 2016-06-24 | OZRK@2004-01-02 | OZRK | 0.15230 | -8.3% | -1.2634% | -8.2% |  |
| 2020-03-18 | SAIC@2013-09-30 | SAIC | -0.09411 | -13.3% | 1.2509% | 8.1% |  |
| 2020-03-16 | LULU@2007-07-30 | LULU | -0.05499 | -21.4% | 1.1752% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.01 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **62,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
