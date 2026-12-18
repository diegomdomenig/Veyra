# r2_ma31_homebuilt_surprise_index_cyclical__mkt

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the un-demeaned exposure, neutralised to the market (and styles) only, so cyclical industries rotate with the index too.

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 14.2% |
| cost-model cost a year | 5.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.51.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.42 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.54 | 0.32 |
| residual Sharpe after momentum and reversal | 0.53 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.41 |
| rank IC x 100 | 0.27 | 0.34 |
| IC t-stat | 1.49 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.63 | 0.95 |
| Sharpe, gross, best-net half-life | 0.54 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | 0.07 |
| best-net half-life | 0 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.53** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.53 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | 0.02 | 0.00 | -0.00 | 0.01 | 0.06 | 0.03 | 0.03 | -0.01 | -0.03 | -0.04 | -0.03 | -0.04 | 0.02 | 0.01 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.54 | -0.63% | 1.79% | 14.2% |
| 2 | -0.25 | 0.44 | -0.69% | 1.63% | 12.9% |
| 5 | -0.41 | 0.20 | -1.08% | 1.37% | 10.8% |
| 10 | -0.45 | 0.08 | -1.17% | 1.14% | 9.1% |
| 20 | -0.39 | 0.03 | -1.00% | 0.83% | 6.6% |
| 40 | -0.42 | -0.06 | -1.08% | 0.67% | 5.4% |
| 60 | -0.33 | 0.00 | -0.85% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.21 | 0.07 | 0.05 | -0.07 | -0.02 | -0.06 | -0.02 | -0.09 | -0.12 | -0.10 | -0.05 | -0.06 | -0.15 | -0.10 | -0.03 | 0.13 | -0.03 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.13 | 2.80 | 1.98 | 2.80 | 1.98 | 2.80 | 1.98 |
| 2013 | 0.22 | 0.72 | -0.40 | 0.72 | -0.40 | 0.72 | -0.40 |
| 2014 | 0.73 | 0.96 | -0.25 | 0.96 | -0.25 | 0.96 | -0.25 |
| 2015 | -0.28 | 0.28 | -0.50 | 0.28 | -0.50 | 0.28 | -0.50 |
| 2016 | 0.56 | 0.82 | 0.21 | 0.82 | 0.21 | 0.82 | 0.21 |
| 2017 | 0.51 | 1.18 | 0.43 | 1.18 | 0.43 | 1.18 | 0.43 |
| 2018 | 0.25 | 0.51 | -0.85 | 0.51 | -0.85 | 0.51 | -0.85 |
| 2019 | -0.15 | -0.57 | -1.06 | -0.57 | -1.06 | -0.57 | -1.06 |
| 2020 | -0.42 | 0.16 | -0.23 | 0.16 | -0.23 | 0.16 | -0.23 |
| 2021 | 0.14 | -0.35 | -1.26 | -0.35 | -1.26 | -0.35 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.29% against 1.42%).
- Against the market: long side 1.13% a year (Sharpe 0.78), short side 0.29% (Sharpe 0.20; positive = its names lagged the market); long share 79%. Raw: long 8.99%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.42% | 0.38 | 0.31 |
| mid | 25% | 0.35% | 0.31 | 0.33 |
| high | 46% | 0.65% | 0.51 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.063% | 4.4% | 1509 |
| TPX@2004-01-02 | TPX | 0.045% | 3.2% | 2517 |
| MTDR@2012-02-02 | MTDR | 0.045% | 3.2% | 1677 |
| CHEF@2011-07-28 | CHEF | 0.038% | 2.7% | 480 |
| SAVE@2011-05-26 | SAVE | 0.038% | 2.7% | 2097 |
| CLF@2004-01-02 | CLF | 0.036% | 2.6% | 2223 |
| GTN@2004-01-02 | GTN | 0.034% | 2.4% | 1698 |
| CHGO@2004-01-02 | BJRI | 0.033% | 2.3% | 2517 |
| CWH@2016-10-07 | CWH | 0.032% | 2.2% | 753 |
| EXAS@2004-01-02 | EXAS | -0.031% | -2.2% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00197 | -84.5% | -0.1663% | -1.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | -1.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | 1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00157 | -86.4% | -0.1356% | -1.0% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00117 | 112.4% | 0.1313% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1303% | 0.9% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | 0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00187 | 65.2% | 0.1217% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1204% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **71,367**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
