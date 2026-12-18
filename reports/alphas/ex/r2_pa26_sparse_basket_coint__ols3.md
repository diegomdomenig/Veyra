# r2_pa26_sparse_basket_coint__ols3

PA26 with plain OLS on the top 3 candidates (signed coefficients, no selection).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 15% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.64 |
| residual Sharpe after momentum and reversal | 0.55 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.71 |
| rank IC x 100 | -0.08 | -0.12 |
| IC t-stat | -0.83 | -1.13 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.75 |
| Sharpe, gross, best-net half-life | -0.16 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.52 |
| best-net half-life | 40 | 60 |
| style R² | 0.60 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.55** | -0.13 | 0.21 | 0.30 |
| unsmoothed (h0) | 0.68 | 0.55 | -0.13 | 0.21 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.17 | -0.14 | 0.00 | 0.01 | 0.06 | -0.71 | -0.06 | -0.22 | -0.28 | 0.27 | 0.29 | 0.21 | 0.22 | -0.20 | 0.60 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.68 | -2.74% | 3.70% | 29.4% |
| 2 | -0.86 | 0.40 | -1.53% | 1.99% | 15.8% |
| 5 | -0.78 | 0.23 | -1.36% | 1.51% | 12.0% |
| 10 | -0.89 | -0.01 | -1.50% | 1.23% | 9.8% |
| 20 | -0.64 | -0.01 | -1.12% | 0.86% | 6.8% |
| 40 | -0.62 | -0.16 | -1.14% | 0.59% | 4.7% |
| 60 | -0.63 | -0.25 | -1.22% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.13 | -0.16 | -0.14 | -0.17 | -0.14 | -0.18 | -0.17 | -0.21 | -0.18 | -0.21 | -0.22 | -0.25 | -0.27 | -0.26 | -0.27 | -0.29 | -0.33 | -0.33 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.22 | -0.45 | 2.22 | -0.45 | 0.43 | -0.06 |
| 2013 | 0.07 | 0.32 | -3.07 | 0.32 | -3.07 | -0.36 | -1.03 |
| 2014 | -0.32 | -1.44 | -4.63 | -1.44 | -4.63 | -0.28 | -0.90 |
| 2015 | -0.33 | -0.28 | -3.14 | -0.28 | -3.14 | -1.36 | -1.88 |
| 2016 | -0.01 | 0.29 | -2.38 | 0.29 | -2.38 | 0.66 | 0.09 |
| 2017 | -0.17 | -0.11 | -3.12 | -0.11 | -3.12 | 0.19 | -0.38 |
| 2018 | -0.39 | 0.22 | -2.48 | 0.22 | -2.48 | -1.68 | -2.17 |
| 2019 | -0.12 | -0.05 | -2.46 | -0.05 | -2.46 | 0.52 | 0.06 |
| 2020 | 0.33 | 2.30 | 1.04 | 2.30 | 1.04 | 0.48 | 0.19 |
| 2021 | -0.13 | 1.07 | -0.82 | 1.07 | -0.82 | -0.74 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.32% against 1.22%).
- Against the market: long side 0.70% a year (Sharpe 0.62), short side 0.52% (Sharpe 0.43; positive = its names lagged the market); long share 58%. Raw: long 8.59%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.33 |
| mid | 51% | 0.62% | 0.58 | 0.33 |
| high | 49% | 0.59% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | 0.052% | 4.2% | 864 |
| NVAX@2004-01-02 | NVAX | 0.049% | 4.0% | 473 |
| AMC@2013-12-18 | AMC | -0.047% | -3.8% | 662 |
| NVRO@2014-11-06 | NVRO | -0.046% | -3.8% | 778 |
| BHE@2004-01-02 | BHE | 0.046% | 3.8% | 1537 |
| INSM@2004-01-02 | INSM | 0.044% | 3.6% | 1004 |
| TPIC@2016-07-22 | TPIC | 0.042% | 3.4% | 372 |
| NKTR@2004-01-02 | NKTR | -0.041% | -3.3% | 971 |
| TNK@2007-12-13 | TNK | 0.040% | 3.3% | 656 |
| ALG@2004-01-02 | ALG | 0.040% | 3.3% | 555 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | CTMX@2015-10-08 | CTMX | -0.01034 | 32.5% | -0.3356% | -2.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00563 | 58.6% | 0.3301% | 2.7% |  |
| 2020-04-06 | ACLS@2004-01-02 | ACLS | -0.02335 | 13.2% | -0.3083% | -2.5% |  |
| 2020-03-24 | TPIC@2016-07-22 | TPIC | 0.00859 | 34.1% | 0.2926% | 2.4% |  |
| 2020-04-06 | DCPH@2017-09-28 | DCPH | 0.02087 | 14.0% | 0.2924% | 2.4% |  |
| 2020-04-06 | FLEX@2004-01-02 | FLEX | -0.01717 | 16.9% | -0.2900% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00212 | 130.0% | 0.2759% | 2.3% |  |
| 2020-03-25 | WGO@2004-01-02 | WGO | -0.01292 | 21.1% | -0.2730% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00186 | 145.0% | 0.2703% | 2.2% |  |
| 2020-04-06 | BHE@2004-01-02 | BHE | 0.01865 | 13.8% | 0.2574% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.05 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **58,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
