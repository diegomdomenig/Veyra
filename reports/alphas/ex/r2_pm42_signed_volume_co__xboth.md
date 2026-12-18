# r2_pm42_signed_volume_co__xboth

Main with plain 12-1 momentum and the sign balance regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.14 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14720% / 14% / 3567% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -1.44 |
| IC t-stat (Newey-West, 10 lags) | -4.60 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.57 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | -0.32 |
| residual Sharpe after momentum and reversal | 0.10 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.45 |
| rank IC x 100 | -0.26 | -0.30 |
| IC t-stat | -4.60 | -4.33 |
| P&L t-stat, gross, unsmoothed | 0.02 | -0.99 |
| Sharpe, gross, best-net half-life | -0.14 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **0.10** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.01 | 0.10 | -0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.09 | 0.12 | -0.03 | 0.01 | 0.14 | -0.01 | 0.06 | -0.31 | 0.04 | 0.08 | 0.06 | -0.11 | 0.00 | -0.11 | 0.22 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.57 | 0.01 | -6.49% | 6.25% | 49.6% |
| 2 | -1.85 | -0.09 | -2.82% | 2.44% | 19.4% |
| 5 | -1.18 | -0.16 | -1.84% | 1.34% | 10.6% |
| 10 | -0.88 | -0.19 | -1.37% | 0.82% | 6.5% |
| 20 | -0.72 | -0.20 | -1.10% | 0.54% | 4.3% |
| 40 | -0.61 | -0.17 | -0.92% | 0.41% | 3.3% |
| 60 | -0.55 | -0.14 | -0.84% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.28 | -0.25 | -0.27 | -0.27 | -0.27 | -0.23 | -0.24 | -0.23 | -0.28 | -0.29 | -0.25 | -0.22 | -0.25 | -0.26 | -0.26 | -0.24 | -0.20 | -0.26 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.99 | -4.94 | 0.99 | -4.94 | 0.61 | 0.12 |
| 2013 | -0.41 | -1.74 | -7.90 | -1.74 | -7.90 | -0.76 | -1.30 |
| 2014 | -0.28 | 0.85 | -4.40 | 0.85 | -4.40 | 0.41 | -0.17 |
| 2015 | -0.21 | -0.59 | -5.49 | -0.59 | -5.49 | -0.77 | -1.26 |
| 2016 | -0.26 | -0.08 | -3.97 | -0.08 | -3.97 | 0.28 | -0.09 |
| 2017 | -0.25 | 0.08 | -5.26 | 0.08 | -5.26 | 0.16 | -0.31 |
| 2018 | -0.01 | 0.74 | -3.90 | 0.74 | -3.90 | -0.62 | -1.05 |
| 2019 | -0.53 | -1.65 | -6.46 | -1.65 | -6.46 | -2.46 | -2.89 |
| 2020 | -0.32 | -0.09 | -4.04 | -0.09 | -4.04 | 0.10 | -0.22 |
| 2021 | -0.20 | 1.02 | -2.44 | 1.02 | -2.44 | 0.97 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: 14720% of the gross P&L (14% of the absolute contributions); top 10 names: 3567%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.19% against 0.01%).
- Against the market: long side 0.47% a year (Sharpe 0.49), short side -0.41% (Sharpe -0.42; positive = its names lagged the market); long share 756%. Raw: long 8.30%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1143% | 0.11% | 0.13 | 0.33 |
| mid | -1557% | -0.15% | -0.17 | 0.34 |
| high | 514% | 0.05% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.132% | 1351.1% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.055% | 561.5% | 985 |
| OMER@2009-10-08 | OMER | 0.048% | 490.8% | 1515 |
| STRP@2013-08-01 |  | -0.047% | -479.4% | 338 |
| CWEI@2004-01-02 |  | 0.046% | 472.6% | 1340 |
| SNTA@2007-02-06 | MDGL | -0.039% | -402.5% | 1092 |
| MW@2004-01-02 | TLRD | 0.039% | 400.9% | 1948 |
| ARNA@2004-01-02 | ARNA | 0.039% | 397.6% | 1614 |
| ZGNX@2010-11-23 | ZGNX | 0.038% | 387.8% | 1347 |
| KPTI@2013-11-06 | KPTI | 0.038% | 386.4% | 1472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00204 | 168.1% | 0.3422% | 349.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00153 | 193.5% | -0.2968% | -303.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00192 | 145.0% | -0.2784% | -284.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00182 | 151.2% | -0.2750% | -281.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00266 | 95.2% | 0.2534% | 259.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00171 | 134.8% | 0.2307% | 235.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00223 | 98.0% | 0.2181% | 223.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00126 | 172.2% | 0.2162% | 221.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00213 | 96.0% | 0.2047% | 209.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00196 | 103.9% | 0.2041% | 208.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.28 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **36,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
