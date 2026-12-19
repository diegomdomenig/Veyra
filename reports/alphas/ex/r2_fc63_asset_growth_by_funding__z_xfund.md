# r2_fc63_asset_growth_by_funding__z_xfund

__xfund with a winsorised z-score.

Family FU-C, catalogue idea FC63; neutralisation: industry+style:beta,vol,size,btop,eyield,leverage,growth; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2747% / 18% / -772% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.18% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,btop,eyield,leverage,growth** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style:beta,vol,size,btop,eyield,leverage,growth** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.09 |
| residual Sharpe after momentum and reversal | 0.12 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.22 |
| rank IC x 100 | 0.23 | 0.47 |
| IC t-stat | 3.40 | 4.88 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.26 |
| Sharpe, gross, best-net half-life | 0.00 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.04 |
| best-net half-life | 60 | 0 |
| style R² | 0.22 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,btop,eyield,leverage,growth): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.12** | -0.04 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.03 | 0.12 | -0.04 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.33 | 0.11 | 0.01 | -0.25 | -0.12 | 0.07 | -0.12 | 0.16 | 0.05 | 0.12 | 0.32 | 0.20 | -0.06 | 0.22 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.03 | -0.83% | 0.67% | 5.3% |
| 2 | -0.28 | -0.04 | -0.88% | 0.51% | 4.0% |
| 5 | -0.29 | -0.06 | -0.89% | 0.46% | 3.7% |
| 10 | -0.29 | -0.07 | -0.90% | 0.43% | 3.4% |
| 20 | -0.29 | -0.07 | -0.86% | 0.40% | 3.2% |
| 40 | -0.25 | -0.04 | -0.72% | 0.37% | 3.0% |
| 60 | -0.21 | 0.00 | -0.60% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.22 | 0.22 | 0.22 | 0.21 | 0.20 | 0.21 | 0.20 | 0.20 | 0.21 | 0.20 | 0.20 | 0.22 | 0.23 | 0.22 | 0.22 | 0.23 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.39 | -0.13 | 0.39 | -0.13 | -0.42 | -0.76 |
| 2013 | -0.14 | -0.25 | -0.60 | -0.25 | -0.60 | 0.12 | -0.12 |
| 2014 | 0.08 | -0.63 | -0.85 | -0.63 | -0.85 | -0.75 | -0.91 |
| 2015 | 0.29 | 0.72 | 0.45 | 0.72 | 0.45 | 0.86 | 0.64 |
| 2016 | 0.06 | 0.72 | 0.40 | 0.72 | 0.40 | 0.05 | -0.18 |
| 2017 | 0.44 | 0.16 | -0.16 | 0.16 | -0.16 | -0.31 | -0.54 |
| 2018 | 0.56 | 0.37 | 0.07 | 0.37 | 0.07 | 0.75 | 0.53 |
| 2019 | 0.23 | -1.62 | -1.95 | -1.62 | -1.95 | -1.70 | -1.94 |
| 2020 | 0.52 | -1.03 | -1.30 | -1.03 | -1.30 | -0.67 | -0.87 |
| 2021 | 0.17 | 1.37 | 1.14 | 1.37 | 1.14 | 1.66 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -2747% of the gross P&L (18% of the absolute contributions); top 10 names: -772%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.68% against 0.09%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 0.02% (Sharpe 0.00; positive = its names lagged the market); long share 68%. Raw: long 7.92%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 637% | 0.60% | 0.39 | 0.30 |
| mid | -762% | -0.72% | -0.32 | 0.37 |
| high | 224% | 0.21% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.187% | -196.9% | 1287 |
| ICPT@2012-10-11 | ICPT | -0.141% | -149.2% | 1269 |
| ALNY@2004-05-28 | ALNY | -0.116% | -122.0% | 1506 |
| NBIX@2004-01-02 | NBIX | -0.108% | -113.9% | 1805 |
| MARA@2014-07-28 | MARA | -0.103% | -108.9% | 251 |
| AMD@2004-01-02 | AMD | 0.101% | 106.1% | 1199 |
| HTI@2004-11-01 | HALO | -0.095% | -100.0% | 1538 |
| AM@2014-11-05 | AM | 0.093% | 97.8% | 210 |
| GEVA@2011-11-04 |  | -0.089% | -93.8% | 669 |
| AXSM@2015-11-19 | AXSM | -0.086% | -91.1% | 455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00550 | 295.4% | -1.6264% | -171.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00558 | 281.1% | -1.5685% | -165.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00565 | 87.3% | -0.4935% | -52.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00516 | 86.9% | -0.4479% | -47.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00234 | 171.6% | -0.4011% | -42.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00465 | 85.8% | -0.3992% | -42.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00602 | -66.0% | 0.3975% | 42.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00265 | 145.0% | -0.3842% | -40.6% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00626 | -59.7% | 0.3735% | 39.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00314 | 114.4% | -0.3594% | -38.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.15 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **88,321**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
