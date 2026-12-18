# r2_pa26_sparse_basket_coint__clus

PA26 with candidates restricted to the stock's residual-correlation cluster C(i) (PA5's clusters of ~12).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.85 |
| residual Sharpe after momentum and reversal | 0.93 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.90 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.10 | -0.56 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.27 |
| Sharpe, gross, best-net half-life | 0.38 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.93** | -0.13 | 0.27 | 0.39 |
| unsmoothed (h0) | 1.02 | 0.93 | -0.13 | 0.27 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.23 | -0.06 | -0.10 | 0.09 | 0.13 | -0.65 | -0.20 | -0.21 | -0.32 | 0.27 | 0.27 | 0.24 | 0.19 | -0.17 | 0.57 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 1.02 | -2.23% | 3.90% | 31.0% |
| 2 | -0.38 | 0.95 | -0.67% | 2.07% | 16.5% |
| 5 | -0.33 | 0.71 | -0.57% | 1.54% | 12.2% |
| 10 | -0.29 | 0.53 | -0.51% | 1.19% | 9.5% |
| 20 | -0.15 | 0.38 | -0.29% | 0.79% | 6.3% |
| 40 | -0.31 | 0.06 | -0.68% | 0.55% | 4.4% |
| 60 | -0.38 | -0.07 | -0.88% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | -0.02 | -0.05 | -0.07 | -0.01 | -0.03 | -0.04 | -0.07 | -0.06 | -0.06 | -0.09 | -0.09 | -0.12 | -0.11 | -0.12 | -0.16 | -0.18 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 3.35 | 0.50 | 3.35 | 0.50 | 2.14 | 1.56 |
| 2013 | -0.05 | 0.37 | -3.91 | 0.37 | -3.91 | -0.01 | -0.79 |
| 2014 | -0.11 | -1.09 | -4.59 | -1.09 | -4.59 | 0.58 | -0.19 |
| 2015 | -0.49 | -1.42 | -4.49 | -1.42 | -4.49 | -0.90 | -1.54 |
| 2016 | 0.22 | 1.58 | -1.15 | 1.58 | -1.15 | 2.22 | 1.55 |
| 2017 | -0.00 | -0.02 | -3.36 | -0.02 | -3.36 | -0.36 | -1.07 |
| 2018 | -0.49 | -0.55 | -3.71 | -0.55 | -3.71 | -1.40 | -2.01 |
| 2019 | 0.14 | 0.80 | -2.15 | 0.80 | -2.15 | 0.42 | -0.18 |
| 2020 | 0.32 | 2.61 | 1.48 | 2.61 | 1.48 | 0.68 | 0.39 |
| 2021 | -0.05 | 1.96 | 0.07 | 1.96 | 0.07 | 0.29 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.88% against 1.92%).
- Against the market: long side 1.23% a year (Sharpe 0.98), short side 0.69% (Sharpe 0.61; positive = its names lagged the market); long share 64%. Raw: long 9.11%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.42% | 0.45 | 0.32 |
| mid | 53% | 1.01% | 0.88 | 0.33 |
| high | 25% | 0.48% | 0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.151% | 7.9% | 578 |
| WDC@2004-01-02 | WDC | 0.052% | 2.7% | 1595 |
| SM@2004-01-02 | SM | 0.048% | 2.5% | 1521 |
| HIBB@2004-01-02 | HIBB | -0.046% | -2.4% | 1736 |
| NSTG@2013-06-26 | NSTG | 0.045% | 2.4% | 469 |
| PVAC@2016-12-28 | PVAC | 0.045% | 2.4% | 188 |
| LL@2007-11-09 | LL | 0.044% | 2.3% | 940 |
| MCO@2004-01-02 | MCO | 0.044% | 2.3% | 1702 |
| SSRI@2004-01-02 | SSRM | -0.043% | -2.2% | 1759 |
| BHI@2004-01-02 | BKR | 0.041% | 2.1% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01524 | 99.8% | 1.5206% | 7.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00432 | 146.0% | 0.6314% | 3.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00424 | 124.5% | 0.5276% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00154 | 193.5% | -0.2971% | -1.6% |  |
| 2020-03-31 | SU@2004-01-02 | SU | 0.01375 | 17.7% | 0.2438% | 1.3% |  |
| 2020-04-06 | ICLR@2004-01-02 | ICLR | 0.02221 | 10.9% | 0.2412% | 1.3% |  |
| 2020-03-24 | OSB@2016-02-19 | OSB | -0.00916 | 25.4% | -0.2329% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2302% | 1.2% |  |
| 2020-03-24 | LL@2007-11-09 | LL | 0.00857 | 26.0% | 0.2223% | 1.2% |  |
| 2020-04-06 | TTD@2016-09-21 | TTD | 0.01147 | 18.5% | 0.2121% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.07 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **59,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
