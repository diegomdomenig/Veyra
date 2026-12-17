# r2_ps6_rev_ex_jump__1530_old

__1530 with today's partial day always reverted (split only t-1 .. t-4): should a loud jump of today be followed, or does it revert like PS3's loud gaps?.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 18.8% |
| cost-model cost a year | 5.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.29% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.71 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.70 |
| residual Sharpe after momentum and reversal | 0.57 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.73 |
| rank IC x 100 | 0.35 | 0.48 |
| IC t-stat | 2.27 | 2.49 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.12 |
| Sharpe, gross, best-net half-life | 0.78 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.57** | 0.02 | 0.78 | 0.72 |
| unsmoothed (h0) | 0.95 | 0.57 | 0.02 | 0.78 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.06 | -0.11 | 0.06 | 0.22 | -0.21 | -0.69 | -0.05 | -0.25 | 0.11 | 0.23 | 0.14 | 0.05 | -0.02 | 0.61 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.95 | -4.85% | 7.88% | 62.5% |
| 2 | -0.39 | 0.92 | -1.39% | 4.43% | 35.1% |
| 5 | -0.09 | 0.85 | -0.34% | 3.15% | 25.0% |
| 10 | 0.06 | 0.78 | 0.22% | 2.36% | 18.8% |
| 20 | 0.06 | 0.60 | 0.21% | 1.75% | 13.9% |
| 40 | -0.05 | 0.35 | -0.19% | 1.31% | 10.4% |
| 60 | -0.13 | 0.21 | -0.51% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.02 | 0.05 | 0.00 | -0.01 | -0.11 | -0.12 | -0.09 | -0.04 | 0.07 | 0.08 | 0.07 | 0.05 | -0.00 | -0.06 | -0.08 | -0.05 | -0.16 | -0.16 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.93 | -3.34 | 1.93 | -3.34 | 1.58 | 0.25 |
| 2013 | 0.61 | 2.69 | -3.32 | 2.69 | -3.32 | 1.31 | -0.34 |
| 2014 | 0.36 | 0.57 | -3.37 | 0.57 | -3.37 | -0.66 | -1.63 |
| 2015 | 0.65 | 1.35 | -2.11 | 1.35 | -2.11 | -0.13 | -1.01 |
| 2016 | 0.13 | 0.65 | -2.59 | 0.65 | -2.59 | 1.04 | -0.01 |
| 2017 | 0.66 | 1.16 | -3.38 | 1.16 | -3.38 | 1.74 | 0.44 |
| 2018 | 0.23 | 0.96 | -3.31 | 0.96 | -3.31 | 0.29 | -0.91 |
| 2019 | -0.35 | -0.60 | -4.18 | -0.60 | -4.18 | 2.04 | 0.91 |
| 2020 | 1.07 | 2.09 | 1.09 | 2.09 | 1.09 | 1.17 | 0.86 |
| 2021 | 0.10 | 0.11 | -1.74 | 0.11 | -1.74 | 0.93 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.30% against 3.28%).
- Against the market: long side 1.60% a year (Sharpe 0.87), short side 1.68% (Sharpe 0.98; positive = its names lagged the market); long share 49%. Raw: long 9.46%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.52% | 1.15 | 0.34 |
| mid | 32% | 1.05% | 0.75 | 0.34 |
| high | 22% | 0.71% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.043% | -1.3% | 2013 |
| GME@2004-01-02 | GME | -0.042% | -1.3% | 2285 |
| GCO@2004-01-02 | GCO | 0.032% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.031% | -0.9% | 545 |
| NAHC@2005-04-21 | HOLI | 0.026% | 0.8% | 2390 |
| KOP@2006-02-01 | KOP | 0.026% | 0.8% | 2496 |
| ASPS@2009-08-10 | ASPS | -0.026% | -0.8% | 2180 |
| CAKE@2004-01-02 | CAKE | 0.026% | 0.8% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.025% | -0.8% | 525 |
| CWEI@2004-01-02 |  | -0.024% | -0.7% | 1336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2216% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1828% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00144 | 121.7% | -0.1751% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1657% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1564% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00065 | 229.0% | -0.1478% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00143 | 99.8% | -0.1426% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1350% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1272% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1244% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.25 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **2,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
