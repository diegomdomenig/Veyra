# r2_fc82_early_reporter_nowcast__ctrl_own

Control: the firm's own latest clipped revenue_sue (its previous quarter) on the main's book (names and sessions where the main has a score).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.17 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.45 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 23% / 15% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0102 / 3.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.07 | 0.10 |
| residual Sharpe after momentum and reversal | 0.17 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.31 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 3.39 | 3.20 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.31 |
| Sharpe, gross, best-net half-life | 0.34 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.38 | **0.17** | 0.43 | 0.04 | 0.32 |
| unsmoothed (h0) | 0.07 | -0.10 | 0.42 | 0.14 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.18 | 0.05 | -0.06 | 0.09 | 0.56 | -0.11 | 0.55 | 0.05 | -0.43 | -0.38 | -0.24 | -0.31 | 0.53 | 0.65 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.07 | -3.27% | 3.56% | 28.3% |
| 2 | -0.27 | 0.17 | -1.53% | 2.31% | 18.4% |
| 5 | -0.26 | 0.21 | -1.04% | 1.70% | 13.5% |
| 10 | -0.04 | 0.38 | -0.15% | 1.25% | 9.9% |
| 20 | 0.08 | 0.33 | 0.26% | 0.53% | 4.2% |
| 40 | 0.13 | 0.34 | 0.40% | 0.40% | 3.2% |
| 60 | 0.14 | 0.34 | 0.42% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.17 | 0.18 | 0.14 | 0.16 | 0.15 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.20 | 0.24 | 0.26 | 0.22 | 0.25 | 0.17 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.26 | -0.25 | 0.09 | -0.53 | 0.96 | 0.67 |
| 2013 | -0.07 | 0.00 | -0.55 | 0.23 | -0.53 | -0.30 | -0.64 |
| 2014 | 0.35 | 2.87 | 2.25 | 1.93 | 1.23 | 1.96 | 1.65 |
| 2015 | 0.44 | 2.03 | 1.61 | 1.60 | 0.99 | 2.55 | 2.31 |
| 2016 | -0.19 | -1.79 | -2.21 | -2.16 | -2.79 | -1.78 | -1.99 |
| 2017 | 0.68 | 1.54 | 1.03 | 2.13 | 1.32 | 1.75 | 1.50 |
| 2018 | 0.53 | -0.18 | -0.74 | 1.16 | 0.49 | 1.15 | 0.91 |
| 2019 | 0.24 | -0.60 | -1.10 | -0.66 | -1.32 | -0.08 | -0.32 |
| 2020 | 0.56 | 0.70 | 0.41 | -0.75 | -1.06 | 0.59 | 0.45 |
| 2021 | -0.05 | 0.04 | -0.29 | -1.01 | -1.44 | -1.19 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.38

- Top 1% of name-days: -21% of the gross P&L (23% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.52% against 1.33%).
- Against the market: long side 1.49% a year (Sharpe 0.59), short side -0.18% (Sharpe -0.08; positive = its names lagged the market); long share 114%. Raw: long 8.32%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.10% | 0.06 | 0.29 |
| mid | 51% | 0.68% | 0.40 | 0.31 |
| high | 42% | 0.56% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.184% | -13.8% | 1955 |
| KMRT@2004-01-02 | SHLD | 0.176% | 13.2% | 1303 |
| PANW@2012-07-20 | PANW | 0.113% | 8.5% | 1674 |
| ULTA@2007-10-25 | ULTA | 0.110% | 8.2% | 2050 |
| HOME@2016-08-04 | HOME | -0.110% | -8.2% | 459 |
| LULU@2007-07-30 | LULU | 0.104% | 7.8% | 2228 |
| STRP@2013-08-01 |  | -0.104% | -7.8% | 328 |
| SANM@2004-01-02 | SANM | 0.101% | 7.5% | 2106 |
| PAY@2005-04-29 |  | -0.100% | -7.5% | 1386 |
| OSTK@2004-01-02 | OSTK | 0.100% | 7.5% | 1208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-25 | GME@2004-01-02 | GME | -0.01490 | 52.7% | -0.7849% | -5.9% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02476 | 28.2% | 0.6994% | 5.2% |  |
| 2019-01-22 | AA@2004-01-02 | ARNC | -0.04159 | -16.0% | 0.6646% | 5.0% |  |
| 2012-01-24 | PLCM@2004-01-02 | PLCM | 0.05001 | 13.2% | 0.6598% | 5.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01103 | -57.2% | -0.6305% | -4.7% |  |
| 2018-01-17 | EXTR@2004-01-02 | EXTR | 0.11250 | 5.4% | 0.6069% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00381 | 151.2% | -0.5760% | -4.3% |  |
| 2018-10-18 | ICHR@2016-12-09 | ICHR | 0.10194 | -5.5% | -0.5567% | -4.2% |  |
| 2019-07-18 | PLXS@2004-01-02 | PLXS | 0.07872 | -6.8% | -0.5338% | -4.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.01192 | 43.1% | 0.5131% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -408% of the gross P&L (27% of the absolute contributions); top 10 names: -307%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.26% against 0.46%).
- Against the market: long side 0.32% a year (Sharpe 0.06), short side 0.08% (Sharpe 0.01; positive = its names lagged the market); long share 81%. Raw: long 4.15%, short -3.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -195% | -0.89% | -0.21 | 0.19 |
| mid | 152% | 0.70% | 0.17 | 0.21 |
| high | 143% | 0.65% | 0.17 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.670% | -146.3% | 31 |
| GME@2004-01-02 | GME | -0.651% | -142.1% | 852 |
| HOME@2016-08-04 | HOME | -0.486% | -106.2% | 217 |
| RH@2012-11-02 | RH | 0.466% | 101.6% | 715 |
| HQY@2014-07-31 | HQY | 0.362% | 78.9% | 554 |
| RAD@2004-01-02 | RAD | -0.349% | -76.2% | 207 |
| SFIX@2017-11-17 | SFIX | -0.349% | -76.1% | 253 |
| NAV@2004-01-02 |  | -0.337% | -73.6% | 1052 |
| OSTK@2004-01-02 | OSTK | 0.332% | 72.5% | 166 |
| SIG@2004-11-16 | SIG | 0.277% | 60.5% | 915 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.04243 | 124.5% | -5.2815% | -115.4% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.09238 | -34.8% | -3.2149% | -70.3% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.08425 | 37.8% | 3.1879% | 69.7% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.07576 | -39.9% | -3.0228% | -66.1% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.06659 | 44.8% | 2.9803% | 65.1% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.08093 | -31.4% | -2.5435% | -55.6% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.03645 | 60.2% | -2.1948% | -48.0% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.05315 | 41.2% | -2.1903% | -47.9% |  |
| 2020-03-18 | HIBB@2004-01-02 | HIBB | 0.07379 | -29.7% | -2.1895% | -47.8% |  |
| 2014-03-27 | SAI@2006-10-13 | LDOS | -0.11227 | -18.4% | 2.0664% | 45.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.26 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **90,015**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
