# r2_pr20_semibeta_spread__mm

Minus βM⁻ ⟂ β alone (252 sessions): short the names that rise in sell-offs.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / -31% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 0.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | -0.00 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | -0.04 |
| residual Sharpe after momentum and reversal | 0.54 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.09 |
| rank IC x 100 | 0.12 | 0.61 |
| IC t-stat | 0.82 | 3.40 |
| P&L t-stat, gross, unsmoothed | 0.84 | -0.13 |
| Sharpe, gross, best-net half-life | 0.20 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.11 |
| best-net half-life | 5 | 60 |
| style R² | 0.69 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.54** | -0.39 | 0.06 | 0.37 |
| unsmoothed (h0) | 0.26 | 0.54 | -0.39 | 0.06 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.03 | -0.52 | 0.02 | 0.03 | -0.29 | -0.59 | 0.03 | -0.31 | 0.12 | 0.37 | 0.36 | 0.48 | 0.38 | -0.38 | 0.69 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.26 | -0.22% | 0.75% | 5.9% |
| 2 | -0.03 | 0.22 | -0.09% | 0.48% | 3.8% |
| 5 | -0.02 | 0.20 | -0.06% | 0.40% | 3.2% |
| 10 | -0.02 | 0.19 | -0.07% | 0.36% | 2.9% |
| 20 | -0.06 | 0.15 | -0.17% | 0.34% | 2.7% |
| 40 | -0.12 | 0.08 | -0.34% | 0.33% | 2.6% |
| 60 | -0.17 | 0.03 | -0.49% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.12 | 0.10 | 0.11 | 0.12 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.19 | 0.61 | 1.19 | 0.61 | 1.07 | 0.70 |
| 2013 | 0.39 | -0.81 | -1.50 | -0.81 | -1.50 | -0.98 | -1.42 |
| 2014 | 0.10 | 0.14 | -0.32 | 0.14 | -0.32 | 0.19 | -0.10 |
| 2015 | -0.42 | -0.13 | -0.47 | -0.13 | -0.47 | -0.08 | -0.30 |
| 2016 | 0.98 | 2.49 | 2.13 | 2.49 | 2.13 | 2.42 | 2.17 |
| 2017 | 0.03 | -0.42 | -0.87 | -0.42 | -0.87 | -0.12 | -0.41 |
| 2018 | -0.49 | -0.34 | -0.81 | -0.34 | -0.81 | -0.50 | -0.79 |
| 2019 | 0.19 | 0.76 | 0.43 | 0.76 | 0.43 | 0.72 | 0.50 |
| 2020 | -0.83 | -0.52 | -0.72 | -0.52 | -0.72 | -0.89 | -1.03 |
| 2021 | 0.63 | 0.87 | 0.59 | 0.87 | 0.59 | 0.91 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.82% against 0.78%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side 0.67% (Sharpe 0.36; positive = its names lagged the market); long share 10%. Raw: long 7.94%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.95% | 0.79 | 0.34 |
| mid | 18% | 0.14% | 0.12 | 0.34 |
| high | -39% | -0.31% | -0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.061% | -7.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.046% | -5.9% | 1532 |
| NVDA@2004-01-02 | NVDA | -0.042% | -5.4% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.040% | -5.2% | 1407 |
| NAV@2004-01-02 |  | -0.038% | -4.9% | 2411 |
| GME@2004-01-02 | GME | 0.037% | 4.7% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.037% | 4.7% | 985 |
| ALNY@2004-05-28 | ALNY | -0.029% | -3.7% | 2517 |
| MKTX@2004-11-05 | MKTX | -0.029% | -3.6% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.029% | -3.6% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00166 | 95.2% | 0.1585% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00071 | 199.7% | 0.1415% | 1.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00180 | 74.6% | 0.1340% | 1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00160 | 83.0% | 0.1331% | 1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00180 | 68.6% | 0.1236% | 1.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00171 | -68.8% | -0.1175% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1169% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00137 | 85.3% | -0.1166% | -1.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00125 | 85.2% | 0.1062% | 1.4% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00168 | -61.8% | 0.1039% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.07 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **4,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
