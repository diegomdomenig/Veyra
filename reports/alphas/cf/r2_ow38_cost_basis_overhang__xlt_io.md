# r2_ow38_cost_basis_overhang__xlt_io

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; z(IO x CGO), resid as __xlt.

Family OW, catalogue idea OW38; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.79 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 17% / 36% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 1.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.63 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.63 |
| residual Sharpe after momentum and reversal | 0.79 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.47 |
| rank IC x 100 | 0.18 | 0.36 |
| IC t-stat | 0.94 | 1.79 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.90 |
| Sharpe, gross, best-net half-life | 0.81 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.35 |
| best-net half-life | 10 | 60 |
| style R² | 0.13 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.81 | **0.79** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.80 | 0.77 | 0.05 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | -0.21 | -0.06 | -0.08 | -0.16 | 0.11 | 0.05 | 0.05 | 0.11 | 0.03 | 0.02 | 0.26 | 0.05 | -0.03 | 0.13 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.80 | 0.15% | 1.29% | 10.2% |
| 2 | 0.31 | 0.73 | 0.65% | 0.65% | 5.1% |
| 5 | 0.45 | 0.81 | 0.94% | 0.50% | 4.0% |
| 10 | 0.48 | 0.81 | 0.99% | 0.43% | 3.4% |
| 20 | 0.46 | 0.77 | 0.93% | 0.39% | 3.1% |
| 40 | 0.44 | 0.75 | 0.91% | 0.37% | 2.9% |
| 60 | 0.44 | 0.74 | 0.91% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.16 | 0.18 | 0.17 | 0.17 | 0.18 | 0.20 | 0.24 | 0.25 | 0.26 | 0.22 | 0.21 | 0.17 | 0.14 | 0.18 | 0.18 | 0.20 | 0.22 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 1.13 | 0.79 | 1.21 | 0.49 | 1.13 | 0.79 |
| 2023 | 0.08 | 0.48 | 0.16 | 0.36 | -0.37 | 0.48 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.81

- Top 1% of name-days: -88% of the gross P&L (17% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.99% against 1.68%).
- Against the market: long side 0.40% a year (Sharpe 0.16), short side 1.29% (Sharpe 0.44; positive = its names lagged the market); long share 24%. Raw: long 1.30%, short 0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 1.86% | 1.16 | 0.39 |
| mid | -38% | -0.64% | -0.44 | 0.32 |
| high | 28% | 0.46% | 0.50 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.416% | 24.8% | 439 |
| CVNA@2017-04-28 | CVNA | 0.242% | 14.4% | 481 |
| PRVB@2018-07-24 |  | 0.237% | 14.1% | 81 |
| SNTA@2007-02-06 | MDGL | -0.221% | -13.2% | 501 |
| EBS@2006-11-15 | EBS | -0.218% | -13.0% | 419 |
| BBIO@2019-06-27 | BBIO | -0.217% | -12.9% | 379 |
| KOD@2018-10-04 | KOD | -0.191% | -11.4% | 40 |
| CUTR@2004-03-31 | CUTR | 0.183% | 10.9% | 461 |
| RDFN@2017-07-28 | RDFN | 0.183% | 10.9% | 420 |
| INGN@2014-02-14 | INGN | 0.182% | 10.8% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00204 | 259.7% | 0.5307% | 15.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00212 | 198.9% | 0.4226% | 12.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00107 | 268.1% | -0.2862% | -8.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00317 | 87.5% | 0.2773% | 8.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00277 | -80.4% | -0.2224% | -6.7% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00217 | 92.9% | 0.2021% | 6.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00243 | -83.1% | 0.2017% | 6.0% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00245 | 75.9% | -0.1861% | -5.6% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00279 | 65.7% | -0.1835% | -5.5% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00284 | -60.9% | 0.1728% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: -102% of the gross P&L (17% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.05% against 1.69%).
- Against the market: long side 0.56% a year (Sharpe 0.21), short side 1.15% (Sharpe 0.38; positive = its names lagged the market); long share 33%. Raw: long 1.47%, short 0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 1.82% | 1.16 | 0.39 |
| mid | -40% | -0.67% | -0.49 | 0.32 |
| high | 32% | 0.54% | 0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.333% | 19.8% | 434 |
| SNTA@2007-02-06 | MDGL | -0.255% | -15.1% | 501 |
| RDFN@2017-07-28 | RDFN | 0.241% | 14.3% | 420 |
| PRVB@2018-07-24 |  | 0.229% | 13.5% | 80 |
| EBS@2006-11-15 | EBS | -0.196% | -11.6% | 419 |
| KOD@2018-10-04 | KOD | -0.187% | -11.1% | 40 |
| AVYA@2018-01-17 | AVYA | 0.187% | 11.1% | 104 |
| BBIO@2019-06-27 | BBIO | -0.184% | -10.9% | 379 |
| ACAD@2004-05-27 | ACAD | -0.174% | -10.3% | 498 |
| INGN@2014-02-14 | INGN | 0.164% | 9.7% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00199 | 259.7% | 0.5162% | 15.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00128 | 268.1% | -0.3431% | -10.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00142 | 198.9% | 0.2822% | 8.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00322 | 87.5% | 0.2821% | 8.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00273 | -80.4% | -0.2192% | -6.5% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00253 | 75.9% | -0.1922% | -5.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00225 | -83.1% | 0.1867% | 5.6% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00198 | 92.9% | 0.1837% | 5.5% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00274 | 65.7% | -0.1804% | -5.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00304 | 57.7% | 0.1753% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **2,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
