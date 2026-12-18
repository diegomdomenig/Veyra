# r2_ps6_rev_ex_jump__1530

PS6 main on the 15:30 panel: day t (close t-1 -> 15:30, 09:30-15:30 volume against its own norm) and t-1 .. t-4.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.39% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.80 |
| residual Sharpe after momentum and reversal | 0.81 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.83 |
| rank IC x 100 | 0.33 | 0.46 |
| IC t-stat | 2.24 | 2.46 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.40 |
| Sharpe, gross, best-net half-life | 0.85 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **0.81** | 0.02 | 0.75 | 0.72 |
| unsmoothed (h0) | 1.10 | 0.81 | 0.02 | 0.75 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.34 | 0.06 | -0.11 | 0.07 | 0.25 | -0.19 | -0.67 | -0.03 | -0.26 | 0.11 | 0.23 | 0.15 | 0.15 | 0.00 | 0.58 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 1.10 | -4.15% | 7.52% | 59.7% |
| 2 | -0.29 | 1.03 | -0.99% | 4.23% | 33.5% |
| 5 | -0.02 | 0.95 | -0.08% | 3.02% | 24.0% |
| 10 | 0.11 | 0.85 | 0.36% | 2.27% | 18.0% |
| 20 | 0.08 | 0.64 | 0.28% | 1.69% | 13.4% |
| 40 | -0.03 | 0.39 | -0.11% | 1.26% | 10.0% |
| 60 | -0.10 | 0.25 | -0.39% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.02 | 0.04 | 0.01 | -0.03 | -0.08 | -0.09 | -0.05 | -0.03 | 0.06 | 0.13 | 0.08 | 0.05 | 0.01 | -0.04 | -0.05 | -0.06 | -0.14 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.72 | -2.47 | 2.72 | -2.47 | 1.76 | 0.40 |
| 2013 | 0.71 | 4.14 | -1.77 | 4.14 | -1.77 | 1.97 | 0.25 |
| 2014 | 0.20 | 0.58 | -3.34 | 0.58 | -3.34 | -0.53 | -1.53 |
| 2015 | 0.61 | 1.52 | -1.85 | 1.52 | -1.85 | -0.11 | -1.00 |
| 2016 | 0.11 | 0.92 | -2.38 | 0.92 | -2.38 | 1.08 | 0.01 |
| 2017 | 0.72 | 1.70 | -2.65 | 1.70 | -2.65 | 2.17 | 0.82 |
| 2018 | 0.06 | 0.23 | -3.92 | 0.23 | -3.92 | 0.18 | -1.06 |
| 2019 | -0.41 | -0.52 | -4.13 | -0.52 | -4.13 | 2.22 | 1.07 |
| 2020 | 1.06 | 2.23 | 1.21 | 2.23 | 1.21 | 1.17 | 0.84 |
| 2021 | 0.02 | 0.00 | -1.97 | 0.00 | -1.97 | 0.84 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.62% against 3.61%).
- Against the market: long side 1.77% a year (Sharpe 1.01), short side 1.84% (Sharpe 1.13; positive = its names lagged the market); long share 49%. Raw: long 9.66%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.69% | 1.33 | 0.33 |
| mid | 30% | 1.09% | 0.79 | 0.34 |
| high | 23% | 0.84% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.036% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.031% | -0.9% | 545 |
| ICPT@2012-10-11 | ICPT | -0.030% | -0.8% | 2013 |
| MVIS@2004-01-02 | MVIS | -0.029% | -0.8% | 232 |
| UAUA@2006-02-02 | UAL | 0.029% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2054 |
| KOP@2006-02-01 | KOP | 0.027% | 0.7% | 2501 |
| WFR@2004-01-02 | SUNE | 0.026% | 0.7% | 671 |
| AMC@2013-12-18 | AMC | -0.026% | -0.7% | 1491 |
| WVE@2015-11-11 | WVE | 0.025% | 0.7% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2257% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1883% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00153 | 121.7% | -0.1861% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00165 | 95.2% | -0.1568% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00145 | 99.8% | -0.1443% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1394% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1391% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1244% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1218% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1197% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.23 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **8,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
