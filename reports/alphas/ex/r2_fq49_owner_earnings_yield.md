# r2_fq49_owner_earnings_yield

Owner earnings yield: (TTM operating cash flow - stock pay - maintenance capex (min of capex and D&A) + after-tax interest expense) / enterprise value at the previous close; ex-financials (variant a).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -184% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.17 |
| residual Sharpe after momentum and reversal | 0.34 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.25 |
| rank IC x 100 | 0.35 | 0.56 |
| IC t-stat | 1.98 | 2.77 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.51 |
| Sharpe, gross, best-net half-life | 0.14 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.74 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.34** | -0.40 | 0.05 | 0.28 |
| unsmoothed (h0) | 0.14 | 0.34 | -0.40 | 0.05 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | -0.43 | -0.02 | 0.06 | -0.15 | -0.50 | -0.06 | -0.48 | 0.10 | 0.42 | 0.42 | 0.67 | 0.44 | -0.36 | 0.74 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.14 | -0.25% | 0.48% | 3.8% |
| 2 | -0.15 | 0.02 | -0.53% | 0.36% | 2.8% |
| 5 | -0.22 | -0.05 | -0.75% | 0.33% | 2.6% |
| 10 | -0.26 | -0.10 | -0.90% | 0.31% | 2.4% |
| 20 | -0.29 | -0.13 | -1.01% | 0.30% | 2.4% |
| 40 | -0.32 | -0.17 | -1.12% | 0.29% | 2.3% |
| 60 | -0.32 | -0.17 | -1.12% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.29 | 0.26 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.18 | 0.17 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 1.36 | 0.86 | 1.36 | 0.86 | 1.36 | 0.86 |
| 2013 | 1.08 | 1.63 | 1.18 | 1.63 | 1.18 | 1.63 | 1.18 |
| 2014 | 1.00 | 0.40 | 0.07 | 0.40 | 0.07 | 0.40 | 0.07 |
| 2015 | 0.09 | -0.09 | -0.32 | -0.09 | -0.32 | -0.09 | -0.32 |
| 2016 | 1.39 | 2.75 | 2.49 | 2.75 | 2.49 | 2.75 | 2.49 |
| 2017 | 0.01 | -1.58 | -1.85 | -1.58 | -1.85 | -1.58 | -1.85 |
| 2018 | -0.23 | -0.60 | -0.85 | -0.60 | -0.85 | -0.60 | -0.85 |
| 2019 | -0.58 | -0.85 | -1.07 | -0.85 | -1.07 | -0.85 | -1.07 |
| 2020 | -1.48 | -1.53 | -1.67 | -1.53 | -1.67 | -1.53 | -1.67 |
| 2021 | 1.57 | 2.13 | 1.98 | 2.13 | 1.98 | 2.13 | 1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -184% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.68% against 0.48%).
- Against the market: long side 0.40% a year (Sharpe 0.19), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 82%. Raw: long 8.28%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | 0.71% | 0.49 | 0.36 |
| mid | -53% | -0.26% | -0.16 | 0.33 |
| high | 7% | 0.03% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.060% | -12.5% | 2478 |
| CD@2004-01-02 | CAR | 0.059% | 12.1% | 2517 |
| HEES@2006-01-31 | HEES | 0.056% | 11.5% | 2412 |
| AVII@2004-01-02 | SRPT | -0.053% | -10.9% | 2327 |
| MOV@2004-01-02 | MOV | 0.049% | 10.0% | 2454 |
| MNK@2013-07-01 | MNK | -0.048% | -9.8% | 1302 |
| W@2014-10-02 | W | -0.047% | -9.7% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.045% | -9.2% | 903 |
| USNA@2004-01-02 | USNA | 0.043% | 8.9% | 2466 |
| AMD@2004-01-02 | AMD | -0.040% | -8.4% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2438% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00133 | 168.1% | -0.2231% | -4.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00228 | 87.7% | 0.2000% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1937% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1714% | -3.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1662% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1592% | -3.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00126 | 124.5% | -0.1564% | -3.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00170 | 86.9% | -0.1476% | -3.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00160 | 91.1% | 0.1456% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.19 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **56,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
