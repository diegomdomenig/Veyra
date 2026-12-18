# r2_in2_buy_vs_pay__ctr0p5

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 60 sessions.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 20% / 54% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.40 |
| residual Sharpe after momentum and reversal | 0.43 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | -0.10 | 0.00 |
| IC t-stat | -0.87 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.37 |
| Sharpe, gross, best-net half-life | 0.53 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.43** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.44 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.00 | -0.04 | 0.05 | 0.02 | 0.05 | -0.10 | 0.09 | 0.01 | -0.01 | -0.08 | -0.05 | -0.04 | 0.04 | 0.03 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.48 | -0.37% | 0.90% | 7.2% |
| 2 | -0.16 | 0.41 | -0.26% | 0.68% | 5.4% |
| 5 | -0.13 | 0.38 | -0.22% | 0.59% | 4.7% |
| 10 | -0.11 | 0.36 | -0.19% | 0.53% | 4.2% |
| 20 | -0.07 | 0.37 | -0.11% | 0.45% | 3.6% |
| 40 | 0.05 | 0.46 | 0.07% | 0.38% | 3.0% |
| 60 | 0.13 | 0.53 | 0.20% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.10 | -0.09 | -0.06 | -0.07 | -0.10 | -0.12 | -0.13 | -0.12 | -0.10 | -0.09 | -0.04 | -0.09 | -0.13 | -0.15 | -0.16 | -0.19 | -0.19 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.20 | -0.17 | 0.43 | -0.30 | 0.20 | -0.17 |
| 2013 | -0.42 | -1.22 | -1.64 | -1.54 | -2.28 | -1.22 | -1.64 |
| 2014 | -0.15 | 0.20 | -0.23 | 0.21 | -0.52 | 0.20 | -0.23 |
| 2015 | -0.79 | 0.57 | 0.15 | -0.23 | -1.01 | 0.57 | 0.15 |
| 2016 | -0.10 | 1.92 | 1.51 | 1.89 | 1.20 | 1.92 | 1.51 |
| 2017 | 0.17 | 0.48 | 0.09 | 1.54 | 0.83 | 0.48 | 0.09 |
| 2018 | -0.09 | -0.43 | -0.82 | -0.05 | -0.72 | -0.43 | -0.82 |
| 2019 | -0.24 | 1.38 | 1.02 | 1.17 | 0.49 | 1.38 | 1.02 |
| 2020 | 0.15 | 1.57 | 1.17 | 0.76 | 0.05 | 1.57 | 1.17 |
| 2021 | -0.08 | 0.17 | -0.22 | 0.34 | -0.31 | 0.17 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 46% of the gross P&L (20% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.66% against 0.80%).
- Against the market: long side 0.66% a year (Sharpe 0.38), short side 0.12% (Sharpe 0.07; positive = its names lagged the market); long share 85%. Raw: long 8.55%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.45% | 0.42 | 0.35 |
| mid | -4% | -0.03% | -0.03 | 0.32 |
| high | 48% | 0.38% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.096% | 12.1% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.092% | 11.6% | 336 |
| ITCI@2014-01-31 | ITCI | 0.072% | 9.0% | 1595 |
| EXAS@2004-01-02 | EXAS | -0.067% | -8.4% | 2517 |
| AVII@2004-01-02 | SRPT | 0.063% | 7.9% | 2328 |
| TDG@2006-03-15 | TDG | 0.060% | 7.6% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.058% | 7.3% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.058% | 7.3% | 568 |
| CCw@2015-06-19 | CC | -0.058% | -7.3% | 1385 |
| DALw@2007-04-26 | DAL | 0.057% | 7.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00379 | 199.7% | 0.7580% | 9.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00297 | 193.5% | 0.5754% | 7.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00429 | 76.3% | -0.3277% | -4.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00365 | 87.7% | -0.3199% | -4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00257 | 119.6% | -0.3079% | -3.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00337 | -81.2% | -0.2739% | -3.4% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00413 | -64.1% | 0.2647% | 3.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00331 | 75.0% | -0.2479% | -3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00166 | 146.0% | 0.2419% | 3.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00364 | 66.2% | -0.2408% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 41% of the gross P&L (24% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.78% against 0.79%).
- Against the market: long side 0.47% a year (Sharpe 0.23), short side 0.30% (Sharpe 0.15; positive = its names lagged the market); long share 61%. Raw: long 8.36%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.69% | 0.62 | 0.34 |
| mid | -21% | -0.17% | -0.14 | 0.32 |
| high | 33% | 0.26% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.081% | 10.2% | 692 |
| CVM@2004-01-02 | CVM | -0.073% | -9.2% | 588 |
| ARVN@2018-09-27 | ARVN | 0.070% | 8.9% | 525 |
| ENPH@2012-03-30 | ENPH | -0.066% | -8.4% | 989 |
| RCII@2004-01-02 | RCII | 0.064% | 8.1% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.063% | 8.0% | 336 |
| MWK@2019-06-12 | ATER | 0.062% | 7.9% | 169 |
| GTHX@2017-05-17 | GTHX | 0.060% | 7.7% | 861 |
| MDCO@2004-01-02 |  | 0.060% | 7.6% | 2034 |
| REXX@2007-07-25 | REXX | -0.059% | -7.5% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00333 | 199.7% | 0.6658% | 8.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00404 | 95.1% | 0.3837% | 4.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00354 | 87.7% | -0.3106% | -4.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00411 | 72.5% | -0.2983% | -3.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00348 | 76.3% | -0.2655% | -3.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00372 | 70.5% | -0.2623% | -3.3% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00435 | -54.9% | 0.2388% | 3.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00374 | -62.3% | 0.2328% | 3.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00373 | -59.5% | 0.2219% | 2.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00333 | -64.0% | -0.2134% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.07 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **22,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
