# r2_fc12_expected_sue_next__flip

-0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3]: F with the latest surprise's sign flipped (the event study's reaction), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.71 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.71 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 39% / -38% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 18.9% |
| cost-model cost a year | 8.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.46 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.22 | 0.11 |
| residual Sharpe after momentum and reversal | 0.71 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.56 |
| rank IC x 100 | 0.03 | -0.03 |
| IC t-stat | 0.59 | -0.54 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.33 |
| Sharpe, gross, best-net half-life | 0.56 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.14 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.71** | -0.10 | -0.14 | 0.03 |
| unsmoothed (h0) | 0.22 | 0.38 | -0.10 | -0.24 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.05 | 0.05 | -0.05 | 0.04 | -0.09 | 0.15 | -0.06 | 0.02 | 0.07 | 0.05 | -0.00 | 0.08 | -0.07 | 0.05 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.22 | -3.04% | 4.00% | 31.7% |
| 2 | -0.07 | 0.56 | -0.28% | 2.39% | 18.9% |
| 5 | -0.32 | 0.42 | -0.74% | 1.46% | 11.6% |
| 10 | -0.52 | 0.25 | -0.78% | 0.90% | 7.2% |
| 20 | -0.67 | 0.00 | -0.90% | 0.65% | 5.2% |
| 40 | -0.82 | -0.25 | -1.15% | 0.55% | 4.4% |
| 60 | -0.85 | -0.35 | -1.27% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.03 | 0.04 | 0.07 | 0.06 | 0.01 | 0.01 | 0.03 | 0.03 | -0.00 | -0.03 | -0.03 | -0.03 | -0.06 | -0.09 | -0.11 | -0.11 | -0.11 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.49 | -0.28 | 0.42 | -0.47 | 0.49 | -0.28 |
| 2013 | -0.16 | -0.02 | -0.84 | -0.32 | -1.51 | -0.02 | -0.84 |
| 2014 | -0.02 | -0.75 | -1.41 | -0.90 | -1.82 | -0.75 | -1.41 |
| 2015 | -0.30 | 1.43 | 0.75 | 0.27 | -0.69 | 1.43 | 0.75 |
| 2016 | 0.16 | 1.39 | 0.75 | 0.81 | -0.05 | 1.39 | 0.75 |
| 2017 | 0.09 | 1.47 | 0.80 | 0.59 | -0.27 | 1.47 | 0.80 |
| 2018 | 0.20 | 0.31 | -0.32 | -0.20 | -0.95 | 0.31 | -0.32 |
| 2019 | 0.28 | 2.35 | 1.76 | 1.73 | 1.00 | 2.35 | 1.76 |
| 2020 | 0.17 | -1.00 | -1.43 | -0.51 | -0.99 | -1.00 | -1.43 |
| 2021 | -0.02 | 0.54 | -0.16 | 0.68 | -0.18 | 0.54 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: 88% of the gross P&L (39% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.76% against 2.34%).
- Against the market: long side 1.80% a year (Sharpe 0.49), short side 0.55% (Sharpe 0.13; positive = its names lagged the market); long share 77%. Raw: long 9.83%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.94% | 0.77 | 0.27 |
| mid | 14% | 0.33% | 0.13 | 0.29 |
| high | 3% | 0.07% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | -0.495% | -21.2% | 1353 |
| SFIX@2017-11-17 | SFIX | 0.412% | 17.6% | 280 |
| CIEN@2004-01-02 | CIEN | -0.267% | -11.4% | 1715 |
| NAV@2004-01-02 | NAV | 0.225% | 9.6% | 1596 |
| RAD@2004-01-02 | RAD | -0.219% | -9.4% | 1041 |
| DBRN@2004-01-02 | ASNA | -0.216% | -9.3% | 924 |
| ABM@2004-01-02 | ABM | 0.208% | 8.9% | 1704 |
| WGO@2004-01-02 | WGO | -0.185% | -7.9% | 1697 |
| ULTA@2007-10-25 | ULTA | -0.176% | -7.5% | 1634 |
| MW@2004-01-02 | TLRD | -0.175% | -7.5% | 1369 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.03695 | 124.5% | -4.5995% | -19.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.02135 | 85.2% | 1.8183% | 7.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.04885 | -29.9% | -1.4618% | -6.3% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.06451 | 22.1% | -1.4282% | -6.1% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.03340 | -38.1% | 1.2718% | 5.4% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.03089 | -41.1% | 1.2698% | 5.4% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | -0.04079 | 31.1% | -1.2681% | -5.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.01834 | 69.1% | -1.2673% | -5.4% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03093 | -39.9% | -1.2339% | -5.3% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.03257 | 37.8% | 1.2325% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 64% of the gross P&L (29% of the absolute contributions); top 10 names: -144%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.86% against 1.18%).
- Against the market: long side 0.16% a year (Sharpe 0.04), short side 1.03% (Sharpe 0.20; positive = its names lagged the market); long share 13%. Raw: long 8.14%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.80% | 0.26 | 0.26 |
| mid | 6% | 0.08% | 0.02 | 0.28 |
| high | 26% | 0.30% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | -0.535% | -45.2% | 456 |
| SFIX@2017-11-17 | SFIX | 0.434% | 36.7% | 114 |
| CIEN@2004-01-02 | CIEN | -0.403% | -34.0% | 582 |
| DSW@2005-06-29 | DBI | -0.379% | -32.0% | 402 |
| KBH@2004-01-02 | KBH | 0.358% | 30.3% | 334 |
| LEN@2004-01-02 | LEN | -0.272% | -22.9% | 338 |
| PIR@2004-01-02 | PIR | -0.253% | -21.3% | 221 |
| OXM@2004-01-02 | OXM | -0.219% | -18.5% | 513 |
| FINL@2004-01-02 | FINL | -0.218% | -18.4% | 168 |
| SCS@2004-01-02 | SCS | -0.216% | -18.3% | 374 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.04608 | 124.5% | -5.7366% | -48.5% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.04856 | -39.9% | -1.9375% | -16.4% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.05000 | -38.1% | 1.9037% | 16.1% |  |
| 2017-09-07 | RH@2012-11-02 | RH | -0.04174 | 44.8% | -1.8683% | -15.8% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04901 | -34.4% | 1.6837% | 14.2% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.04697 | -34.8% | -1.6345% | -13.8% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.04310 | 37.8% | 1.6309% | 13.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.05418 | -29.9% | -1.6213% | -13.7% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.05005 | -31.4% | -1.5730% | -13.3% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | -0.04710 | 31.1% | -1.4645% | -12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.02 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **62,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
