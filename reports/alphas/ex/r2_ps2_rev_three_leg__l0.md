# r2_ps2_rev_three_leg__l0

lambda = 0: the overnight leg left out (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.99 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.99% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.62 |
| residual Sharpe after momentum and reversal | 0.99 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.85 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.49 | 0.57 |
| P&L t-stat, gross, unsmoothed | 2.38 | 1.80 |
| Sharpe, gross, best-net half-life | 0.71 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.09 | **0.99** | -0.01 | 0.83 | 0.86 |
| unsmoothed (h0) | 0.98 | 0.58 | 0.00 | 0.66 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.04 | -0.12 | 0.07 | 0.28 | -0.36 | -0.58 | -0.13 | -0.28 | 0.19 | 0.30 | 0.21 | 0.21 | -0.06 | 0.61 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.46 | 0.98 | -7.54% | 10.27% | 81.5% |
| 2 | -0.74 | 1.09 | -2.47% | 5.85% | 46.4% |
| 5 | -0.21 | 1.05 | -0.72% | 4.05% | 32.1% |
| 10 | 0.01 | 0.95 | 0.05% | 2.98% | 23.6% |
| 20 | 0.02 | 0.71 | 0.08% | 2.18% | 17.3% |
| 40 | -0.09 | 0.41 | -0.34% | 1.62% | 12.8% |
| 60 | -0.18 | 0.24 | -0.69% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.03 | -0.08 | 0.03 | 0.12 | -0.09 | -0.15 | -0.16 | 0.08 | 0.23 | 0.13 | 0.04 | -0.00 | 0.01 | 0.05 | 0.01 | 0.02 | -0.16 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 2.15 | -1.44 | 3.60 | -3.15 | 1.88 | 0.91 |
| 2013 | 0.14 | 2.82 | -1.74 | 2.47 | -5.84 | 0.87 | -0.54 |
| 2014 | -0.24 | 0.23 | -2.38 | -0.70 | -5.80 | -0.52 | -1.35 |
| 2015 | 0.35 | 1.22 | -1.37 | 1.42 | -3.57 | -0.59 | -1.37 |
| 2016 | -0.44 | -0.06 | -2.80 | 0.28 | -4.58 | 0.69 | -0.30 |
| 2017 | 0.25 | 1.60 | -1.60 | 1.46 | -4.56 | 0.76 | -0.31 |
| 2018 | 0.26 | 0.89 | -2.22 | 1.60 | -3.85 | -0.61 | -1.55 |
| 2019 | -0.58 | -0.12 | -2.92 | -1.05 | -6.41 | 1.76 | 0.82 |
| 2020 | 0.52 | 2.09 | 1.28 | 2.04 | 0.54 | 1.20 | 0.87 |
| 2021 | -0.29 | 1.19 | -0.31 | 0.25 | -2.57 | 1.72 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.09

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.59% against 3.63%).
- Against the market: long side 2.07% a year (Sharpe 1.14), short side 1.56% (Sharpe 0.96; positive = its names lagged the market); long share 57%. Raw: long 9.95%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.98% | 0.73 | 0.34 |
| mid | 44% | 1.59% | 1.19 | 0.34 |
| high | 29% | 1.06% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.046% | -1.3% | 2328 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2055 |
| CZR@2012-02-08 |  | -0.029% | -0.8% | 1823 |
| AMC@2013-12-18 | AMC | -0.028% | -0.8% | 1491 |
| SIG@2004-11-16 | SIG | 0.027% | 0.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.7% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.7% | 2517 |
| CVI@2007-10-23 | CVI | -0.026% | -0.7% | 2517 |
| HA@2004-01-02 | HA | -0.025% | -0.7% | 2370 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.7% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00144 | 199.7% | -0.2875% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2268% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00161 | 140.1% | 0.2254% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00116 | 171.6% | 0.1998% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1474% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1451% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00131 | 109.7% | 0.1436% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1434% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1422% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1386% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.94% against 2.98%).
- Against the market: long side 1.57% a year (Sharpe 0.95), short side 1.42% (Sharpe 0.94; positive = its names lagged the market); long share 53%. Raw: long 9.45%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.96% | 0.78 | 0.34 |
| mid | 43% | 1.28% | 0.98 | 0.34 |
| high | 25% | 0.74% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -1.7% | 2285 |
| AVII@2004-01-02 | SRPT | -0.030% | -1.0% | 2327 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 1.0% | 1087 |
| CZR@2012-02-08 |  | -0.029% | -1.0% | 1819 |
| WATT@2014-03-28 | WATT | 0.028% | 0.9% | 669 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 2054 |
| BAS@2005-12-09 | BAS | 0.026% | 0.9% | 1383 |
| CHRS@2014-11-06 | CHRS | 0.025% | 0.9% | 1491 |
| VRX@2004-01-02 | BHC | 0.025% | 0.8% | 2517 |
| FLXN@2014-02-12 |  | 0.025% | 0.8% | 1231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2472% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2441% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.1989% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00086 | 199.7% | -0.1721% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1444% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1428% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1348% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1318% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 130.4% | -0.1235% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1159% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **75,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
