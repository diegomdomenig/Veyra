# r2_ma31_homebuilt_surprise_index_cyclical__mkt_d60

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: ``__mkt`` with decay 60 (kernel truncated at 150).

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 33% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.58.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.13 |
| residual Sharpe after momentum and reversal | 0.44 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.11 |
| rank IC x 100 | 0.08 | 0.01 |
| IC t-stat | 0.48 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.39 |
| Sharpe, gross, best-net half-life | 0.24 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.14 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.44** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.44 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.01 | -0.05 | 0.01 | 0.03 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | -0.01 | 0.02 | 0.01 | 0.01 | 0.01 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.41 | -0.84% | 1.66% | 13.2% |
| 2 | -0.33 | 0.26 | -0.86% | 1.31% | 10.4% |
| 5 | -0.24 | 0.24 | -0.63% | 1.01% | 8.0% |
| 10 | -0.52 | -0.11 | -1.37% | 0.84% | 6.7% |
| 20 | -0.67 | -0.30 | -1.73% | 0.69% | 5.5% |
| 40 | -0.65 | -0.33 | -1.69% | 0.58% | 4.6% |
| 60 | -0.60 | -0.31 | -1.60% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.02 | -0.12 | -0.08 | 0.02 | -0.01 | -0.05 | -0.08 | -0.11 | -0.13 | -0.20 | -0.08 | -0.03 | -0.11 | -0.14 | -0.20 | -0.21 | -0.21 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.04 | 2.82 | 2.13 | 2.82 | 2.13 | 1.67 | 1.04 |
| 2013 | 0.58 | 1.76 | 0.30 | 1.76 | 0.30 | 1.22 | 0.49 |
| 2014 | -0.26 | -0.83 | -1.66 | -0.83 | -1.66 | -1.18 | -1.78 |
| 2015 | -0.76 | -0.06 | -0.90 | -0.06 | -0.90 | 0.29 | -0.32 |
| 2016 | 0.03 | -0.31 | -0.98 | -0.31 | -0.98 | -0.14 | -0.55 |
| 2017 | 0.40 | 0.98 | 0.07 | 0.98 | 0.07 | 0.75 | 0.34 |
| 2018 | -0.39 | -0.65 | -1.65 | -0.65 | -1.65 | -0.90 | -1.45 |
| 2019 | 0.46 | 0.72 | 0.28 | 0.72 | 0.28 | 0.74 | 0.41 |
| 2020 | -0.51 | -0.15 | -0.54 | -0.15 | -0.54 | -0.19 | -0.51 |
| 2021 | 0.29 | 1.01 | 0.25 | 1.01 | 0.25 | 0.80 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.90% against 1.07%).
- Against the market: long side 0.96% a year (Sharpe 0.65), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.82%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.57% | 0.52 | 0.31 |
| mid | 8% | 0.08% | 0.07 | 0.33 |
| high | 39% | 0.42% | 0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.064% | 6.0% | 1509 |
| TPX@2004-01-02 | TPX | 0.049% | 4.6% | 2517 |
| GME@2004-01-02 | GME | 0.049% | 4.6% | 2285 |
| MTDR@2012-02-02 | MTDR | 0.045% | 4.2% | 1677 |
| EHTH@2006-10-13 | EHTH | 0.042% | 3.9% | 1824 |
| CHEF@2011-07-28 | CHEF | 0.039% | 3.7% | 480 |
| SAVE@2011-05-26 | SAVE | 0.032% | 2.9% | 2097 |
| SM@2004-01-02 | SM | 0.030% | 2.8% | 2307 |
| W@2014-10-02 | W | 0.030% | 2.8% | 1257 |
| NBIX@2004-01-02 | NBIX | -0.028% | -2.7% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | 2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00197 | -84.5% | -0.1663% | -1.6% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00124 | 121.7% | 0.1510% | 1.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | 1.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00157 | -86.4% | -0.1356% | -1.3% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00117 | 112.4% | 0.1313% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1303% | 1.2% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | 1.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00187 | 65.2% | 0.1217% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1204% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.04 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **71,507**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
