# r2_fc3_fund_breadth__late

The main score only from 60 sessions after t_Q on (names outside at 0): does breadth still earn once the surprise drift is over?.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 18% / -30% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.08 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.12 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.34 | 1.55 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.26 |
| Sharpe, gross, best-net half-life | 0.28 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.09** | 0.26 | 0.01 | 0.27 |
| unsmoothed (h0) | -0.08 | -0.18 | 0.30 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.03 | 0.03 | -0.00 | -0.02 | 0.45 | -0.02 | 0.28 | 0.11 | -0.24 | -0.22 | -0.07 | -0.15 | 0.38 | 0.33 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.08 | -6.50% | 5.64% | 44.8% |
| 2 | -0.72 | -0.20 | -4.60% | 3.04% | 24.1% |
| 5 | -0.68 | -0.24 | -3.15% | 1.80% | 14.3% |
| 10 | -0.50 | -0.08 | -1.64% | 1.12% | 8.9% |
| 20 | -0.29 | 0.09 | -0.73% | 0.72% | 5.7% |
| 40 | -0.09 | 0.23 | -0.22% | 0.51% | 4.1% |
| 60 | -0.02 | 0.28 | -0.05% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.03 | 0.05 | 0.07 | 0.09 | 0.13 | 0.10 | 0.11 | 0.13 | 0.14 | 0.12 | 0.11 | 0.13 | 0.12 | 0.10 | 0.13 | 0.12 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.66 | 0.26 | -0.79 | -1.59 | 0.66 | 0.26 |
| 2013 | 0.15 | 1.03 | 0.61 | 0.38 | -0.70 | 1.03 | 0.61 |
| 2014 | -0.33 | -0.02 | -0.48 | -0.17 | -1.21 | -0.02 | -0.48 |
| 2015 | 0.20 | 1.29 | 0.96 | -0.00 | -0.83 | 1.29 | 0.96 |
| 2016 | 0.03 | -1.11 | -1.39 | -0.61 | -1.47 | -1.11 | -1.39 |
| 2017 | 0.49 | 1.77 | 1.48 | 1.53 | 0.84 | 1.77 | 1.48 |
| 2018 | -0.11 | -0.44 | -0.72 | -0.55 | -1.23 | -0.44 | -0.72 |
| 2019 | 0.07 | -1.03 | -1.36 | 0.50 | -0.22 | -1.03 | -1.36 |
| 2020 | -0.05 | -0.37 | -0.60 | -0.35 | -1.01 | -0.37 | -0.60 |
| 2021 | -0.01 | 1.78 | 1.48 | -0.77 | -1.49 | 1.78 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -20% of the gross P&L (18% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.54% against 0.65%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side 0.49% (Sharpe 0.33; positive = its names lagged the market); long share 22%. Raw: long 8.01%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.02 | 0.34 |
| mid | 90% | 0.58% | 0.44 | 0.33 |
| high | 6% | 0.04% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GERN@2004-01-02 | GERN | -0.181% | -28.0% | 59 |
| CPE@2004-01-02 | CPE | 0.160% | 24.7% | 417 |
| APPY@2007-08-28 | RIOT | -0.138% | -21.3% | 415 |
| NTN@2004-01-02 | BTX | 0.110% | 16.9% | 127 |
| TMHC@2013-04-10 | TMHC | -0.089% | -13.7% | 1663 |
| SPWRA@2008-09-30 | SPWR | 0.083% | 12.9% | 2331 |
| NHTC@2015-02-17 | NHTC | 0.073% | 11.3% | 566 |
| ANGI@2011-11-17 | ANGI | -0.073% | -11.3% | 1883 |
| MVIS@2004-01-02 | MVIS | -0.068% | -10.6% | 232 |
| BRY@2018-07-26 | BRY | -0.068% | -10.5% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.01785 | -62.9% | -1.1232% | -17.4% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.01729 | -50.3% | 0.8702% | 13.5% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.01809 | 35.5% | 0.6430% | 10.0% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | 0.02274 | -22.6% | -0.5129% | -7.9% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00873 | -49.9% | 0.4358% | 6.8% |  |
| 2018-09-28 | GERN@2004-01-02 | GERN | 0.01798 | -23.8% | -0.4282% | -6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00217 | 193.5% | -0.4193% | -6.5% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.01927 | 21.5% | 0.4138% | 6.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00428 | 95.9% | 0.4109% | 6.4% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.00942 | -41.4% | 0.3899% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 259% of the gross P&L (26% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.82% against -0.62%).
- Against the market: long side -3.23% a year (Sharpe -0.51), short side 2.61% (Sharpe 0.43; positive = its names lagged the market); long share 520%. Raw: long 3.29%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 455% | -2.84% | -0.52 | 0.34 |
| mid | -188% | 1.17% | 0.25 | 0.30 |
| high | -168% | 1.04% | 0.26 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDC@2004-01-02 | MDC | 0.595% | -95.4% | 895 |
| SAGE@2014-07-18 | SAGE | -0.520% | 83.5% | 85 |
| APPY@2007-08-28 | RIOT | -0.501% | 80.3% | 120 |
| SPWH@2014-04-17 | SPWH | -0.430% | 69.0% | 60 |
| CREE@2004-01-02 | CREE | 0.428% | -68.6% | 290 |
| MOS@2004-10-25 | MOS | -0.412% | 66.1% | 297 |
| GERN@2004-01-02 | GERN | -0.409% | 65.6% | 40 |
| ALNY@2004-05-28 | ALNY | -0.367% | 58.9% | 180 |
| TMHC@2013-04-10 | TMHC | -0.343% | 55.1% | 656 |
| FUL@2004-01-02 | FUL | 0.339% | -54.3% | 225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | SPWH@2014-04-17 | SPWH | -0.20864 | 16.0% | -3.3382% | 53.6% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.06179 | 53.0% | -3.2772% | 52.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02277 | 124.5% | 2.8345% | -45.5% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.05611 | -50.3% | 2.8242% | -45.4% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.10292 | -25.7% | -2.6476% | 42.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.04036 | -62.9% | -2.5392% | 40.8% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.08362 | -29.8% | 2.4954% | -40.1% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.06990 | 33.3% | -2.3299% | 37.4% |  |
| 2018-11-28 | CHS@2004-01-02 | CHS | -0.06315 | -34.6% | 2.1825% | -35.0% |  |
| 2017-09-15 | NCMI@2007-02-08 | NCMI | 0.11467 | 18.2% | 2.0920% | -33.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.11 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **58,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
