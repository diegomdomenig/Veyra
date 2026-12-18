# r2_pr2_lowrisk_short_leg_kink__iv

Only the iv63 hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -241% / 14% / -17% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | -0.01 |
| residual Sharpe after momentum and reversal | 0.57 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.12 |
| rank IC x 100 | 0.34 | 0.72 |
| IC t-stat | 3.41 | 4.96 |
| P&L t-stat, gross, unsmoothed | 1.48 | -0.02 |
| Sharpe, gross, best-net half-life | 0.50 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.57** | -0.08 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.47 | 0.46 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.02 | -0.50 | 0.13 | 0.01 | -0.40 | -0.15 | -0.02 | -0.05 | 0.13 | 0.11 | 0.16 | 0.38 | 0.21 | -0.23 | 0.47 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.47 | -0.49% | 1.14% | 9.0% |
| 2 | -0.05 | 0.45 | -0.09% | 0.71% | 5.6% |
| 5 | 0.04 | 0.45 | 0.08% | 0.57% | 4.5% |
| 10 | 0.09 | 0.46 | 0.18% | 0.49% | 3.9% |
| 20 | 0.14 | 0.47 | 0.30% | 0.42% | 3.3% |
| 40 | 0.20 | 0.49 | 0.44% | 0.37% | 2.9% |
| 60 | 0.23 | 0.50 | 0.49% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.32 | 0.32 | 0.33 | 0.34 | 0.35 | 0.33 | 0.33 | 0.34 | 0.33 | 0.34 | 0.34 | 0.33 | 0.32 | 0.34 | 0.32 | 0.31 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 1.30 | 0.89 | 1.72 | 0.73 | 1.30 | 0.89 |
| 2013 | 0.36 | 0.89 | 0.50 | 0.50 | -0.54 | 0.89 | 0.50 |
| 2014 | 0.13 | 0.77 | 0.44 | 0.29 | -0.74 | 0.77 | 0.44 |
| 2015 | 0.20 | 0.84 | 0.55 | 1.53 | 0.72 | 0.84 | 0.55 |
| 2016 | 0.41 | 0.62 | 0.34 | -0.16 | -0.87 | 0.62 | 0.34 |
| 2017 | 0.24 | 0.47 | 0.15 | -0.53 | -1.40 | 0.47 | 0.15 |
| 2018 | 0.24 | 0.81 | 0.46 | 1.27 | 0.23 | 0.81 | 0.46 |
| 2019 | 0.48 | -0.09 | -0.37 | 0.70 | -0.09 | -0.09 | -0.37 |
| 2020 | 0.05 | -1.02 | -1.25 | -0.86 | -1.40 | -1.02 | -1.25 |
| 2021 | 0.79 | 1.46 | 1.28 | 1.27 | 0.82 | 1.46 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -241% of the gross P&L (14% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.26% against 1.09%).
- Against the market: long side 0.99% a year (Sharpe 0.89), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 8.86%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.93% | 0.69 | 0.34 |
| mid | 13% | 0.14% | 0.12 | 0.33 |
| high | 2% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.082% | 7.6% | 985 |
| TSLA@2010-06-29 | TSLA | -0.069% | -6.3% | 2517 |
| GEB@2004-01-02 | INO | 0.063% | 5.8% | 1259 |
| CVNA@2017-04-28 | CVNA | -0.060% | -5.5% | 857 |
| CD@2004-01-02 | CAR | -0.054% | -5.0% | 1059 |
| EXAS@2004-01-02 | EXAS | -0.050% | -4.6% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.050% | -4.6% | 1403 |
| AMD@2004-01-02 | AMD | -0.048% | -4.4% | 1532 |
| BAS@2005-12-09 | BAS | 0.047% | 4.3% | 1383 |
| SM@2004-01-02 | SM | -0.041% | -3.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00264 | -81.4% | -0.2149% | -2.0% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00168 | 119.6% | 0.2006% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.1993% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1909% | -1.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00175 | 108.3% | -0.1891% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1876% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1789% | -1.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00279 | 62.5% | 0.1744% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1654% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1587% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -215% of the gross P&L (13% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.03% against 0.90%).
- Against the market: long side 0.75% a year (Sharpe 0.53), short side 0.09% (Sharpe 0.05; positive = its names lagged the market); long share 89%. Raw: long 8.62%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.91% | 0.81 | 0.35 |
| mid | 5% | 0.05% | 0.05 | 0.34 |
| high | -7% | -0.06% | -0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.053% | -5.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.050% | -5.6% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.045% | 5.0% | 985 |
| SKYW@2004-01-02 | SKYW | -0.043% | -4.8% | 2517 |
| PTLA@2013-05-22 |  | -0.043% | -4.8% | 1399 |
| SM@2004-01-02 | SM | -0.041% | -4.6% | 2307 |
| GES@2004-01-02 | GES | -0.039% | -4.3% | 2517 |
| ANAB@2017-01-26 | ANAB | 0.038% | 4.3% | 940 |
| CVNA@2017-04-28 | CVNA | -0.037% | -4.2% | 857 |
| BLI@2004-01-02 | BIG | -0.037% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00197 | 112.2% | 0.2208% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2150% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00147 | 120.1% | 0.1769% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1517% | -1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00138 | 106.0% | 0.1458% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00117 | 124.5% | -0.1453% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1434% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1326% | -1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00148 | 89.7% | 0.1324% | 1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00115 | 114.4% | -0.1316% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.38 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **7,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
