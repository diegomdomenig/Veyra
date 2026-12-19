# value_composite

Rank-average of book/price, TTM earnings/price, TTM operating cash flow/price, TTM sales/price and TTM operating income/EV (at least two of them).

Family D, catalogue idea D1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -413% / 13% / -250% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.27% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.13 |
| residual Sharpe after momentum and reversal | 0.22 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.18 |
| rank IC x 100 | 0.07 | 0.18 |
| IC t-stat | 0.32 | 0.74 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.41 |
| Sharpe, gross, best-net half-life | 0.04 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.83 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.22** | -0.59 | 0.15 | 0.41 |
| unsmoothed (h0) | 0.04 | 0.22 | -0.59 | 0.15 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.15 | -0.41 | -0.03 | 0.07 | -0.10 | -0.58 | -0.13 | -0.47 | 0.04 | 0.44 | 0.53 | 0.66 | 0.49 | -0.37 | 0.83 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.04 | -0.62% | 0.53% | 4.2% |
| 2 | -0.20 | -0.06 | -0.85% | 0.35% | 2.8% |
| 5 | -0.26 | -0.12 | -1.08% | 0.31% | 2.5% |
| 10 | -0.30 | -0.17 | -1.25% | 0.29% | 2.3% |
| 20 | -0.33 | -0.20 | -1.39% | 0.28% | 2.2% |
| 40 | -0.36 | -0.23 | -1.49% | 0.28% | 2.2% |
| 60 | -0.37 | -0.24 | -1.52% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.01 | -0.00 | -0.02 | -0.04 | -0.04 | -0.05 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.52 | 1.15 | 1.52 | 1.15 | 1.52 | 1.15 |
| 2013 | 0.89 | 0.55 | 0.15 | 0.55 | 0.15 | 0.55 | 0.15 |
| 2014 | 0.69 | 0.13 | -0.17 | 0.13 | -0.17 | 0.13 | -0.17 |
| 2015 | -0.56 | -0.67 | -0.86 | -0.67 | -0.86 | -0.67 | -0.86 |
| 2016 | 1.52 | 2.33 | 2.13 | 2.33 | 2.13 | 2.33 | 2.13 |
| 2017 | -0.40 | -1.43 | -1.69 | -1.43 | -1.69 | -1.43 | -1.69 |
| 2018 | -1.20 | -1.55 | -1.76 | -1.55 | -1.76 | -1.55 | -1.76 |
| 2019 | -0.48 | -0.07 | -0.23 | -0.07 | -0.23 | -0.07 | -0.23 |
| 2020 | -1.67 | -1.07 | -1.19 | -1.07 | -1.19 | -1.07 | -1.19 |
| 2021 | 1.17 | 1.78 | 1.63 | 1.78 | 1.63 | 1.78 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -413% of the gross P&L (13% of the absolute contributions); top 10 names: -250%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.35% against 0.16%).
- Against the market: long side 0.42% a year (Sharpe 0.18), short side -0.27% (Sharpe -0.12; positive = its names lagged the market); long share 270%. Raw: long 8.31%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 635% | 1.00% | 0.68 | 0.34 |
| mid | -317% | -0.50% | -0.28 | 0.33 |
| high | -218% | -0.34% | -0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.071% | -45.2% | 2478 |
| STRP@2013-08-01 |  | -0.054% | -34.4% | 564 |
| CVNA@2017-04-28 | CVNA | -0.053% | -33.7% | 903 |
| W@2014-10-02 | W | -0.050% | -31.6% | 1574 |
| AVII@2004-01-02 | SRPT | -0.042% | -26.7% | 2327 |
| MKTX@2004-11-05 | MKTX | -0.042% | -26.6% | 2483 |
| FOSL@2004-01-02 | FOSL | -0.042% | -26.3% | 2053 |
| URI@2004-01-02 | URI | 0.042% | 26.3% | 2491 |
| TASR@2004-01-02 | AXON | -0.041% | -25.8% | 2266 |
| DPZ@2004-07-13 | DPZ | -0.041% | -25.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00138 | 151.2% | -0.2089% | -13.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00122 | 168.1% | -0.2049% | -13.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1852% | -11.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1786% | -11.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1666% | -10.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00137 | 91.1% | 0.1244% | 7.9% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00204 | -60.4% | -0.1229% | -7.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1184% | -7.5% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00221 | -51.0% | 0.1125% | 7.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00063 | 172.2% | -0.1087% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | -0.10 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **75,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
