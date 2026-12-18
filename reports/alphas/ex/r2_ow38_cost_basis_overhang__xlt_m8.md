# r2_ow38_cost_basis_overhang__xlt_m8

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, cost window 8 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.11 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.25 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 17% / 6% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.88 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.53% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.96 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.96 |
| residual Sharpe after momentum and reversal | 1.11 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.98 |
| rank IC x 100 | 0.16 | 0.31 |
| IC t-stat | 2.32 | 3.20 |
| P&L t-stat, gross, unsmoothed | 3.20 | 2.66 |
| Sharpe, gross, best-net half-life | 1.20 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.67 |
| best-net half-life | 20 | 10 |
| style R² | 0.20 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.21 | **1.11** | 0.12 | 0.02 | 0.08 |
| unsmoothed (h0) | 1.13 | 0.95 | 0.11 | 0.09 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | -0.04 | 0.03 | -0.03 | -0.21 | 0.25 | -0.04 | 0.12 | 0.16 | -0.29 | -0.16 | -0.10 | -0.09 | 0.10 | 0.20 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 1.13 | 0.61% | 1.29% | 10.3% |
| 2 | 0.68 | 1.16 | 1.26% | 0.65% | 5.1% |
| 5 | 0.78 | 1.18 | 1.44% | 0.48% | 3.8% |
| 10 | 0.84 | 1.21 | 1.53% | 0.41% | 3.2% |
| 20 | 0.86 | 1.20 | 1.53% | 0.36% | 2.8% |
| 40 | 0.81 | 1.14 | 1.42% | 0.33% | 2.6% |
| 60 | 0.80 | 1.13 | 1.38% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.18 | 0.17 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.22 | 0.22 | 0.20 | 0.21 | 0.22 | 0.24 | 0.24 | 0.24 | 0.24 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.50 | -0.91 | -0.78 | -1.69 | -0.24 | -0.62 |
| 2013 | 0.14 | 1.11 | 0.65 | 0.60 | -0.49 | 1.18 | 0.75 |
| 2014 | 0.37 | 2.72 | 2.26 | 2.42 | 1.35 | 2.68 | 2.26 |
| 2015 | 0.01 | 0.66 | 0.25 | 0.26 | -0.69 | 1.10 | 0.72 |
| 2016 | -0.14 | 2.87 | 2.48 | 2.71 | 1.80 | 2.53 | 2.17 |
| 2017 | 0.02 | 0.66 | 0.30 | 0.41 | -0.42 | 0.60 | 0.26 |
| 2018 | 0.15 | 0.66 | 0.28 | 0.72 | -0.12 | 0.53 | 0.17 |
| 2019 | 0.14 | 0.40 | 0.05 | 0.54 | -0.35 | 0.51 | 0.19 |
| 2020 | 0.61 | 1.98 | 1.66 | 2.83 | 2.18 | 1.60 | 1.30 |
| 2021 | 0.55 | 1.43 | 1.17 | 0.91 | 0.37 | 1.59 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.21

- Top 1% of name-days: 16% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.16% against 2.19%).
- Against the market: long side 1.13% a year (Sharpe 0.68), short side 1.08% (Sharpe 0.51; positive = its names lagged the market); long share 51%. Raw: long 8.99%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.69% | 0.59 | 0.36 |
| mid | 37% | 0.81% | 0.75 | 0.33 |
| high | 31% | 0.69% | 0.70 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.070% | 3.2% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.065% | 3.0% | 1122 |
| ATRA@2014-10-16 | ATRA | -0.060% | -2.7% | 1059 |
| ESPR@2013-06-26 | ESPR | -0.059% | -2.7% | 1389 |
| SM@2004-01-02 | SM | 0.059% | 2.7% | 2307 |
| SVU@2004-01-02 |  | 0.058% | 2.6% | 1220 |
| GME@2004-01-02 | GME | 0.057% | 2.6% | 2285 |
| PLCE@2004-01-02 | PLCE | 0.054% | 2.5% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.052% | -2.4% | 1394 |
| LORL@2005-12-08 | LORL | -0.052% | -2.4% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00237 | 199.7% | 0.4727% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00227 | 146.0% | 0.3314% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00197 | 168.1% | -0.3304% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00210 | 145.0% | -0.3037% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00215 | 130.0% | 0.2791% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00254 | 108.0% | 0.2744% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00229 | 119.6% | -0.2740% | -1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00261 | 96.0% | -0.2506% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00204 | 112.4% | -0.2291% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00185 | 112.2% | 0.2072% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 25% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.09% against 2.15%).
- Against the market: long side 1.33% a year (Sharpe 0.71), short side 0.83% (Sharpe 0.37; positive = its names lagged the market); long share 62%. Raw: long 9.21%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.73% | 0.59 | 0.36 |
| mid | 38% | 0.82% | 0.72 | 0.33 |
| high | 28% | 0.61% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.097% | 4.5% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.071% | 3.3% | 1118 |
| PLCE@2004-01-02 | PLCE | 0.065% | 3.0% | 2517 |
| SVU@2004-01-02 |  | 0.063% | 2.9% | 1213 |
| PRTA@2012-12-21 | PRTA | 0.062% | 2.9% | 1516 |
| ADS@2004-01-02 | ADS | 0.056% | 2.6% | 2517 |
| MDP@2004-01-02 |  | 0.053% | 2.5% | 2498 |
| ASIXw@2016-09-15 | ASIX | 0.053% | 2.5% | 576 |
| WATT@2014-03-28 | WATT | -0.051% | -2.4% | 547 |
| SNCR@2006-06-15 | SNCR | 0.050% | 2.3% | 1602 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00234 | 199.7% | 0.4675% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00249 | 145.0% | -0.3616% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00189 | 168.1% | -0.3175% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00224 | 130.0% | 0.2918% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00189 | 146.0% | 0.2763% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00229 | 119.6% | -0.2740% | -1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00269 | 96.0% | -0.2586% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00230 | 108.0% | 0.2482% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00211 | 112.2% | 0.2371% | 1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00230 | -92.8% | 0.2137% | 1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.08 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **36,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
