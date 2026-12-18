# r2_pr20_semibeta_spread__c_mm

Minus βM⁻ ⟂ β alone on centred returns (252 sessions).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 12% / -20% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | -0.00 |
| residual Sharpe after momentum and reversal | 0.53 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.13 |
| rank IC x 100 | 0.22 | 0.73 |
| IC t-stat | 1.67 | 4.11 |
| P&L t-stat, gross, unsmoothed | 1.08 | -0.00 |
| Sharpe, gross, best-net half-life | 0.28 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.07 |
| best-net half-life | 5 | 60 |
| style R² | 0.63 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.53** | -0.30 | 0.07 | 0.26 |
| unsmoothed (h0) | 0.34 | 0.53 | -0.30 | 0.07 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.54 | 0.03 | 0.02 | -0.31 | -0.50 | 0.02 | -0.23 | 0.13 | 0.33 | 0.31 | 0.47 | 0.35 | -0.35 | 0.63 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.34 | -0.09% | 0.76% | 6.0% |
| 2 | 0.02 | 0.29 | 0.05% | 0.48% | 3.8% |
| 5 | 0.03 | 0.28 | 0.09% | 0.40% | 3.2% |
| 10 | 0.03 | 0.26 | 0.08% | 0.36% | 2.9% |
| 20 | -0.00 | 0.22 | -0.01% | 0.34% | 2.7% |
| 40 | -0.07 | 0.16 | -0.18% | 0.33% | 2.6% |
| 60 | -0.12 | 0.10 | -0.31% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.23 | 0.24 | 0.25 | 0.25 | 0.25 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.20 | 0.57 | 1.20 | 0.57 | 1.12 | 0.70 |
| 2013 | 0.41 | -0.71 | -1.42 | -0.71 | -1.42 | -0.92 | -1.36 |
| 2014 | 0.16 | 0.19 | -0.29 | 0.19 | -0.29 | 0.25 | -0.06 |
| 2015 | -0.14 | 0.17 | -0.23 | 0.17 | -0.23 | 0.23 | -0.02 |
| 2016 | 0.92 | 2.30 | 1.88 | 2.30 | 1.88 | 2.23 | 1.95 |
| 2017 | 0.19 | -0.21 | -0.68 | -0.21 | -0.68 | 0.09 | -0.22 |
| 2018 | -0.41 | -0.29 | -0.81 | -0.29 | -0.81 | -0.46 | -0.79 |
| 2019 | 0.28 | 0.85 | 0.46 | 0.85 | 0.46 | 0.82 | 0.55 |
| 2020 | -0.66 | -0.45 | -0.66 | -0.45 | -0.66 | -0.84 | -0.99 |
| 2021 | 0.80 | 1.07 | 0.77 | 1.07 | 0.77 | 1.11 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.96% against 0.92%).
- Against the market: long side 0.12% a year (Sharpe 0.09), short side 0.76% (Sharpe 0.45; positive = its names lagged the market); long share 14%. Raw: long 7.99%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 1.00% | 0.84 | 0.34 |
| mid | 25% | 0.23% | 0.20 | 0.34 |
| high | -33% | -0.30% | -0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.063% | -6.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.045% | -4.9% | 1532 |
| NVDA@2004-01-02 | NVDA | -0.039% | -4.2% | 2517 |
| NAV@2004-01-02 |  | -0.038% | -4.1% | 2411 |
| NVAX@2004-01-02 | NVAX | 0.038% | 4.1% | 985 |
| GME@2004-01-02 | GME | 0.037% | 4.0% | 2285 |
| SHOP@2015-05-21 | SHOP | -0.036% | -3.9% | 1311 |
| ALNY@2004-05-28 | ALNY | -0.033% | -3.5% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.030% | -3.2% | 1595 |
| CODX@2017-07-12 | CODX | 0.028% | 3.1% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00171 | 95.2% | 0.1630% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00075 | 199.7% | 0.1494% | 1.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00184 | 74.6% | 0.1373% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00178 | 68.6% | 0.1220% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1208% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00141 | 85.3% | -0.1206% | -1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00138 | 83.0% | 0.1146% | 1.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00123 | 85.2% | 0.1051% | 1.1% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00201 | -52.4% | -0.1050% | -1.1% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.00240 | 43.7% | 0.1050% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.17 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **5,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
