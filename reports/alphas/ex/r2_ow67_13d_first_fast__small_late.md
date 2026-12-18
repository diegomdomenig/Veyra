# r2_ow67_13d_first_fast__small_late

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, next-day filings.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 389% / 54% / -123% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -4.78 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 20.3% |
| cost-model cost a year | 49.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.10.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | 0.01 |
| residual Sharpe after momentum and reversal | 0.09 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.01 |
| rank IC x 100 | 0.64 | -0.09 |
| IC t-stat | 1.78 | -0.40 |
| P&L t-stat, gross, unsmoothed | 0.16 | 0.03 |
| Sharpe, gross, best-net half-life | 0.05 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.21 |
| best-net half-life | 0 | 60 |
| style R² | 0.01 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.09** | -0.01 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.09 | -0.01 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.01 | 0.02 | -0.01 | -0.05 | -0.01 | 0.01 | -0.03 | 0.01 | 0.01 | -0.02 | -0.01 | -0.03 | 0.00 | 0.01 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.05 | -2.30% | 2.56% | 20.3% |
| 2 | -0.43 | -0.21 | -4.28% | 2.05% | 16.3% |
| 5 | -0.54 | -0.34 | -4.86% | 1.54% | 12.2% |
| 10 | -0.63 | -0.45 | -4.56% | 1.06% | 8.4% |
| 20 | -0.47 | -0.30 | -2.54% | 0.65% | 5.2% |
| 40 | -0.35 | -0.19 | -1.67% | 0.51% | 4.1% |
| 60 | -0.31 | -0.15 | -1.44% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.81 | 0.55 | 0.35 | 0.28 | 0.21 | -0.06 | 0.37 | 0.46 | 0.27 | 0.25 | 0.47 | 0.46 | 0.74 | 1.06 | 0.94 | 0.71 | 0.99 | 0.85 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | -1.48 | -1.92 | -1.48 | -1.92 | -1.48 | -1.92 |
| 2013 | -0.02 | 1.35 | 0.99 | 1.35 | 0.99 | 1.35 | 0.99 |
| 2014 | 1.24 | -1.01 | -1.51 | -1.01 | -1.51 | -1.01 | -1.51 |
| 2015 | 0.71 | 0.64 | 0.14 | 0.64 | 0.14 | 0.64 | 0.14 |
| 2016 | 0.45 | 0.21 | -0.21 | 0.21 | -0.21 | 0.21 | -0.21 |
| 2017 | 0.07 | 1.24 | 0.92 | 1.24 | 0.92 | 1.24 | 0.92 |
| 2018 | -1.10 | 0.48 | 0.06 | 0.48 | 0.06 | 0.48 | 0.06 |
| 2019 | 0.53 | 0.36 | -0.06 | 0.36 | -0.06 | 0.36 | -0.06 |
| 2020 | 1.01 | -1.36 | -1.60 | -1.36 | -1.60 | -1.36 | -1.60 |
| 2021 | 3.70 | 0.68 | 0.38 | 0.68 | 0.38 | 0.68 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 389% of the gross P&L (54% of the absolute contributions); top 10 names: -123%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.40% against 0.37%).
- Against the market: long side 0.24% a year (Sharpe 0.03), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share 60%. Raw: long 4.37%, short -4.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 286% | 1.05% | 0.17 | 0.19 |
| mid | -167% | -0.61% | -0.12 | 0.15 |
| high | -19% | -0.07% | -0.05 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.118% | -305.8% | 1099 |
| CUTR@2004-03-31 | CUTR | 0.597% | 163.3% | 431 |
| CRSP@2016-10-19 | CRSP | 0.497% | 135.9% | 413 |
| MGLN@2004-01-06 | MGLN | -0.440% | -120.4% | 1099 |
| KNL@2004-12-14 |  | 0.436% | 119.2% | 1053 |
| GORO@2010-08-30 | GORO | -0.435% | -118.9% | 204 |
| EGRX@2014-02-12 | EGRX | 0.398% | 108.9% | 745 |
| FINL@2004-01-02 |  | 0.393% | 107.5% | 721 |
| WMS@2014-07-25 | WMS | -0.390% | -106.8% | 707 |
| CDXS@2010-04-22 | CDXS | -0.389% | -106.4% | 321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | -204.1% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | 153.2% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | -116.6% |  |
| 2017-02-07 | FMI@2013-09-25 | FMI | 0.30903 | 12.3% | 3.8035% | 104.1% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.40349 | 8.3% | 3.3429% | 91.5% |  |
| 2017-04-25 | STRP@2013-08-01 | STRP | 0.20374 | 16.3% | 3.3200% | 90.9% |  |
| 2013-04-17 | GORO@2010-08-30 | GORO | 0.28143 | -11.1% | -3.1205% | -85.4% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | 79.3% |  |
| 2013-04-15 | GORO@2010-08-30 | GORO | 0.28046 | -9.9% | -2.7889% | -76.4% |  |
| 2017-08-09 | WMS@2014-07-25 | WMS | 0.35429 | -7.8% | -2.7556% | -75.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.10 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **54,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
