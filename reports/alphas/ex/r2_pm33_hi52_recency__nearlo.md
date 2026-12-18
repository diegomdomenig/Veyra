# r2_pm33_hi52_recency__nearlo

Recency among the half of the universe farthest below its 252-session high only.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0057 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.86% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.38 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.33 |
| residual Sharpe after momentum and reversal | 0.06 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.39 |
| rank IC x 100 | 0.39 | 0.47 |
| IC t-stat | 3.66 | 3.83 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.13 |
| Sharpe, gross, best-net half-life | 0.29 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.06** | 0.57 | 0.07 | 0.60 |
| unsmoothed (h0) | 0.39 | 0.06 | 0.57 | 0.07 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.07 | 0.08 | -0.04 | 0.01 | -0.03 | 0.73 | -0.06 | 0.38 | 0.07 | -0.28 | -0.32 | -0.15 | -0.23 | 0.21 | 0.59 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.39 | -1.05% | 2.10% | 16.7% |
| 2 | -0.02 | 0.38 | -0.06% | 1.06% | 8.4% |
| 5 | 0.07 | 0.39 | 0.23% | 0.75% | 6.0% |
| 10 | 0.08 | 0.35 | 0.26% | 0.59% | 4.7% |
| 20 | 0.06 | 0.30 | 0.20% | 0.48% | 3.8% |
| 40 | 0.06 | 0.28 | 0.18% | 0.41% | 3.2% |
| 60 | 0.08 | 0.29 | 0.25% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.37 | 0.37 | 0.34 | 0.35 | 0.39 | 0.42 | 0.40 | 0.38 | 0.37 | 0.43 | 0.40 | 0.39 | 0.40 | 0.36 | 0.34 | 0.32 | 0.34 | 0.34 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.89 | -0.07 | 0.89 | -0.07 | 0.30 | 0.01 |
| 2013 | 0.34 | 0.28 | -0.88 | 0.28 | -0.88 | 0.97 | 0.70 |
| 2014 | 0.14 | 0.07 | -0.84 | 0.07 | -0.84 | 0.79 | 0.51 |
| 2015 | 1.16 | 1.43 | 0.85 | 1.43 | 0.85 | 1.49 | 1.31 |
| 2016 | -0.22 | -1.35 | -2.07 | -1.35 | -2.07 | -1.51 | -1.71 |
| 2017 | 0.30 | 1.01 | 0.20 | 1.01 | 0.20 | 1.24 | 1.00 |
| 2018 | 0.23 | -0.20 | -1.02 | -0.20 | -1.02 | -0.94 | -1.16 |
| 2019 | 0.10 | -0.22 | -0.89 | -0.22 | -0.89 | -0.19 | -0.41 |
| 2020 | 0.29 | 0.29 | -0.19 | 0.29 | -0.19 | 0.44 | 0.24 |
| 2021 | 1.05 | 1.34 | 0.72 | 1.34 | 0.72 | 0.57 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -58% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.33% against 1.30%).
- Against the market: long side 0.41% a year (Sharpe 0.14), short side 0.90% (Sharpe 0.25; positive = its names lagged the market); long share 31%. Raw: long 8.28%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.40 |
| mid | 70% | 0.92% | 0.56 | 0.34 |
| high | 30% | 0.40% | 0.29 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 | ARIA | 0.051% | 3.9% | 872 |
| SDRL@2010-04-15 | SDRL | 0.050% | 3.8% | 841 |
| COUP@2014-03-07 | QUOT | -0.049% | -3.7% | 1479 |
| MOXC@2016-11-15 | MOXC | -0.048% | -3.7% | 85 |
| STRP@2013-08-01 |  | 0.047% | 3.6% | 539 |
| TROX@2012-06-18 | TROX | 0.045% | 3.5% | 1217 |
| AEGR@2010-10-22 | AEGR | 0.045% | 3.5% | 672 |
| ATRO@2004-01-02 | ATRO | -0.043% | -3.3% | 1498 |
| ZONA@2004-01-02 | RPRX | 0.042% | 3.2% | 624 |
| RUBI@2014-04-02 | MGNI | 0.042% | 3.2% | 801 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00242 | 172.2% | 0.4163% | 3.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00208 | 199.7% | 0.4159% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00205 | 193.5% | -0.3966% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00184 | 168.1% | -0.3088% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00274 | 87.3% | 0.2388% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2358% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00155 | 145.0% | 0.2242% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00127 | 170.8% | 0.2173% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00166 | 130.0% | -0.2164% | -1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00163 | 124.5% | 0.2032% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.30 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **28,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
