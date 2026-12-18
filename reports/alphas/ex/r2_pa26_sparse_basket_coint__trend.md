# r2_pa26_sparse_basket_coint__trend

PA26 with a linear time trend in the fit (the spread net of the stock's relative drift, extrapolated through the period).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.21 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.85% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.21 |
| residual Sharpe after momentum and reversal | 1.08 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.28 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 1.50 | 1.38 |
| P&L t-stat, gross, unsmoothed | 3.12 | 3.10 |
| Sharpe, gross, best-net half-life | 1.10 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.07 |
| best-net half-life | 5 | 5 |
| style R² | 0.32 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.08** | -0.01 | 0.29 | 0.39 |
| unsmoothed (h0) | 1.33 | 1.08 | -0.01 | 0.29 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.30 | 0.04 | -0.11 | 0.07 | 0.22 | -0.07 | -0.44 | 0.05 | -0.29 | 0.07 | 0.16 | 0.12 | 0.11 | 0.01 | 0.32 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 1.33 | -2.07% | 4.11% | 32.6% |
| 2 | -0.20 | 1.17 | -0.33% | 2.07% | 16.5% |
| 5 | 0.05 | 1.10 | 0.07% | 1.41% | 11.2% |
| 10 | -0.02 | 0.77 | -0.03% | 0.94% | 7.5% |
| 20 | -0.15 | 0.47 | -0.23% | 0.71% | 5.7% |
| 40 | -0.37 | 0.13 | -0.61% | 0.58% | 4.6% |
| 60 | -0.34 | 0.11 | -0.59% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.09 | 0.06 | 0.06 | 0.09 | 0.07 | 0.04 | 0.02 | 0.02 | 0.05 | 0.02 | 0.02 | -0.01 | -0.01 | -0.02 | -0.08 | -0.09 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 3.18 | -0.54 | 3.18 | -0.54 | 2.43 | 1.16 |
| 2013 | 0.25 | 1.63 | -2.65 | 1.63 | -2.65 | 0.22 | -1.40 |
| 2014 | 0.16 | 0.41 | -3.09 | 0.41 | -3.09 | 0.83 | -0.58 |
| 2015 | -0.27 | -0.99 | -4.63 | -0.99 | -4.63 | -0.70 | -2.14 |
| 2016 | 0.30 | 1.89 | -1.35 | 1.89 | -1.35 | 2.23 | 0.97 |
| 2017 | 0.14 | 0.37 | -3.31 | 0.37 | -3.31 | 0.12 | -1.38 |
| 2018 | -0.21 | 0.17 | -3.89 | 0.17 | -3.89 | -0.52 | -2.11 |
| 2019 | -0.02 | -0.12 | -3.49 | -0.12 | -3.49 | 0.51 | -0.82 |
| 2020 | 0.34 | 2.98 | 1.68 | 2.98 | 1.68 | 2.12 | 1.55 |
| 2021 | 0.08 | 2.10 | 0.13 | 2.10 | 0.13 | 2.23 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.36% against 2.29%).
- Against the market: long side 1.28% a year (Sharpe 1.18), short side 1.01% (Sharpe 1.05; positive = its names lagged the market); long share 56%. Raw: long 9.16%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.38% | 0.45 | 0.33 |
| mid | 45% | 1.02% | 1.00 | 0.33 |
| high | 38% | 0.88% | 1.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NSTG@2013-06-26 | NSTG | 0.045% | 2.0% | 570 |
| NVRO@2014-11-06 | NVRO | 0.037% | 1.6% | 1366 |
| URI@2004-01-02 | URI | 0.037% | 1.6% | 2243 |
| ZUMZ@2005-05-06 | ZUMZ | -0.036% | -1.6% | 2181 |
| RNT@2004-01-02 | PRG | 0.034% | 1.5% | 2040 |
| VSAT@2004-01-02 | VSAT | 0.034% | 1.5% | 1799 |
| SAH@2004-01-02 | SAH | 0.033% | 1.4% | 2163 |
| NX@2008-04-24 | NX | 0.032% | 1.4% | 2037 |
| DCPH@2017-09-28 | DCPH | 0.032% | 1.4% | 624 |
| SPLK@2012-04-19 | SPLK | 0.031% | 1.3% | 1706 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2881% | -1.3% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | 0.01081 | 25.2% | 0.2721% | 1.2% |  |
| 2020-03-24 | WHR@2004-01-02 | WHR | 0.00919 | 29.6% | 0.2719% | 1.2% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00838 | 32.3% | -0.2710% | -1.2% |  |
| 2020-03-24 | VSAT@2004-01-02 | VSAT | 0.00846 | 29.7% | 0.2515% | 1.1% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01551 | 15.5% | 0.2400% | 1.1% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00735 | 32.4% | 0.2379% | 1.0% |  |
| 2020-03-24 | CTMX@2015-10-08 | CTMX | -0.00727 | 32.5% | -0.2358% | -1.0% |  |
| 2020-04-06 | DCPH@2017-09-28 | DCPH | 0.01576 | 14.0% | 0.2207% | 1.0% |  |
| 2020-04-06 | AVYA@2018-01-17 | AVYA | 0.01688 | 12.4% | 0.2092% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.14 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **60,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
