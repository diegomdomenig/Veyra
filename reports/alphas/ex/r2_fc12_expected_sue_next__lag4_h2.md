# r2_fc12_expected_sue_next__lag4_h2

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15, kept 2 sessions after the window ends (the release day and the next).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.75 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 25% / 9% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 10.9% |
| cost-model cost a year | 3.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.86 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.41 | 0.43 |
| residual Sharpe after momentum and reversal | 0.75 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.85 |
| rank IC x 100 | 0.04 | 0.00 |
| IC t-stat | 0.87 | 0.09 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.39 |
| Sharpe, gross, best-net half-life | 0.76 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.20 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.75** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.46 | -0.00 | -0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.01 | 0.00 | -0.02 | 0.00 | 0.00 | -0.01 | -0.13 | 0.06 | 0.03 | 0.05 | -0.07 | 0.09 | -0.02 | 0.04 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.41 | -2.15% | 3.89% | 30.9% |
| 2 | -0.11 | 0.55 | -0.42% | 2.33% | 18.5% |
| 5 | 0.03 | 0.76 | 0.07% | 1.38% | 10.9% |
| 10 | -0.01 | 0.73 | -0.02% | 0.87% | 6.9% |
| 20 | -0.22 | 0.40 | -0.28% | 0.56% | 4.5% |
| 40 | -0.57 | -0.04 | -0.74% | 0.43% | 3.4% |
| 60 | -0.74 | -0.25 | -0.97% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.09 | 0.09 | 0.07 | 0.10 | 0.13 | 0.11 | 0.08 | 0.11 | 0.08 | 0.03 | 0.08 | 0.05 | 0.04 | -0.00 | -0.03 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.15 | 0.33 | 0.63 | -0.18 | 1.15 | 0.33 |
| 2013 | -0.04 | -0.06 | -0.81 | -0.39 | -1.39 | -0.06 | -0.81 |
| 2014 | -0.09 | -0.22 | -1.02 | -1.17 | -2.11 | -0.22 | -1.02 |
| 2015 | -0.13 | 1.22 | 0.46 | 1.19 | 0.33 | 1.22 | 0.46 |
| 2016 | 0.19 | 3.07 | 2.30 | 2.06 | 1.10 | 3.07 | 2.30 |
| 2017 | -0.06 | 1.26 | 0.48 | 0.58 | -0.36 | 1.26 | 0.48 |
| 2018 | 0.00 | 1.50 | 0.70 | 0.84 | -0.13 | 1.50 | 0.70 |
| 2019 | 0.03 | 0.43 | -0.24 | 0.40 | -0.30 | 0.43 | -0.24 |
| 2020 | 0.31 | -1.06 | -1.65 | -0.95 | -1.65 | -1.06 | -1.65 |
| 2021 | 0.22 | 1.05 | 0.35 | 1.47 | 0.51 | 1.05 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 76% of the gross P&L (25% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.68% against 1.69%).
- Against the market: long side 1.50% a year (Sharpe 0.73), short side 0.20% (Sharpe 0.10; positive = its names lagged the market); long share 88%. Raw: long 9.41%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.97% | 0.70 | 0.29 |
| mid | 16% | 0.27% | 0.20 | 0.31 |
| high | 26% | 0.45% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.190% | -11.2% | 1711 |
| CONN@2004-01-02 | CONN | 0.127% | 7.5% | 1670 |
| RAD@2004-01-02 | RAD | 0.117% | 6.9% | 1446 |
| LE@2014-04-07 | LE | 0.108% | 6.4% | 1417 |
| KFY@2004-01-02 | KFY | 0.103% | 6.1% | 2274 |
| WGO@2004-01-02 | WGO | -0.102% | -6.1% | 1967 |
| SCS@2004-01-02 | SCS | -0.102% | -6.0% | 2097 |
| KMX@2004-01-02 | KMX | 0.097% | 5.7% | 2231 |
| ULTA@2007-10-25 | ULTA | -0.097% | -5.7% | 2171 |
| CAG@2004-01-02 | CAG | 0.091% | 5.4% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00854 | 85.2% | 0.7271% | 4.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00550 | 124.5% | -0.6847% | -4.1% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.01933 | -32.5% | 0.6272% | 3.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.01292 | 43.1% | -0.5565% | -3.3% |  |
| 2013-09-25 | DBRN@2004-01-02 | ASNA | 0.02981 | 15.8% | 0.4716% | 2.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.01555 | -29.9% | -0.4653% | -2.8% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.01280 | -33.4% | 0.4277% | 2.5% |  |
| 2015-06-25 | METH@2004-01-09 | MEI | -0.01571 | -27.1% | 0.4263% | 2.5% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.01348 | -29.8% | -0.4023% | -2.4% |  |
| 2013-06-12 | ULTA@2007-10-25 | ULTA | -0.02676 | 14.9% | -0.3979% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 84% of the gross P&L (28% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.06% against 1.97%).
- Against the market: long side 1.84% a year (Sharpe 0.44), short side 0.14% (Sharpe 0.03; positive = its names lagged the market); long share 93%. Raw: long 9.52%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.15% | 0.36 | 0.28 |
| mid | -20% | -0.40% | -0.14 | 0.29 |
| high | 62% | 1.22% | 0.46 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.520% | -26.4% | 506 |
| AIR@2004-01-02 | AIR | -0.342% | -17.3% | 606 |
| SIG@2004-11-16 | SIG | -0.305% | -15.4% | 686 |
| FRAN@2011-07-22 | FRAN | 0.301% | 15.2% | 347 |
| NAV@2004-01-02 | NAV | 0.280% | 14.2% | 565 |
| SFIX@2017-11-17 | SFIX | 0.273% | 13.8% | 139 |
| CONN@2004-01-02 | CONN | 0.272% | 13.8% | 478 |
| RH@2012-11-02 | RH | -0.271% | -13.7% | 526 |
| CIEN@2004-01-02 | CIEN | -0.258% | -13.1% | 666 |
| SCS@2004-01-02 | SCS | -0.255% | -12.9% | 512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.02133 | 124.5% | -2.6557% | -13.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.02669 | 85.2% | 2.2730% | 11.5% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.06258 | -29.8% | -1.8679% | -9.5% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04922 | -34.4% | 1.6907% | 8.6% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.04668 | -32.5% | 1.5150% | 7.7% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.04152 | -33.4% | 1.3874% | 7.0% |  |
| 2020-03-24 | BBBY@2004-01-02 | BBBY | 0.04819 | 28.3% | 1.3613% | 6.9% |  |
| 2019-09-12 | MCFT@2015-07-17 | MCFT | -0.05715 | -23.3% | 1.3340% | 6.8% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.03713 | -33.8% | 1.2547% | 6.4% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03004 | -39.9% | -1.1984% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **62,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
