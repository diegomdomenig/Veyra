# r2_fq49_owner_earnings_yield__nosbc

As the main score without the stock-pay charge (variant c).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.24 |
| residual Sharpe after momentum and reversal | 0.45 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.33 |
| rank IC x 100 | 0.35 | 0.52 |
| IC t-stat | 2.02 | 2.63 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.73 |
| Sharpe, gross, best-net half-life | 0.23 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.45** | -0.40 | 0.06 | 0.29 |
| unsmoothed (h0) | 0.23 | 0.45 | -0.40 | 0.06 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.43 | -0.02 | 0.07 | -0.13 | -0.51 | -0.06 | -0.49 | 0.09 | 0.41 | 0.41 | 0.67 | 0.42 | -0.35 | 0.73 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.23 | 0.04% | 0.49% | 3.9% |
| 2 | -0.07 | 0.10 | -0.25% | 0.36% | 2.8% |
| 5 | -0.14 | 0.03 | -0.47% | 0.33% | 2.6% |
| 10 | -0.18 | -0.01 | -0.61% | 0.31% | 2.4% |
| 20 | -0.21 | -0.05 | -0.71% | 0.30% | 2.3% |
| 40 | -0.23 | -0.08 | -0.80% | 0.29% | 2.3% |
| 60 | -0.23 | -0.08 | -0.80% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.29 | 0.26 | 0.23 | 0.22 | 0.21 | 0.19 | 0.19 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 1.31 | 0.83 | 1.31 | 0.83 | 1.31 | 0.83 |
| 2013 | 1.01 | 1.62 | 1.17 | 1.62 | 1.17 | 1.62 | 1.17 |
| 2014 | 1.17 | 0.87 | 0.53 | 0.87 | 0.53 | 0.87 | 0.53 |
| 2015 | 0.10 | 0.06 | -0.18 | 0.06 | -0.18 | 0.06 | -0.18 |
| 2016 | 1.38 | 2.87 | 2.60 | 2.87 | 2.60 | 2.87 | 2.60 |
| 2017 | 0.03 | -1.49 | -1.77 | -1.49 | -1.77 | -1.49 | -1.77 |
| 2018 | -0.15 | -0.39 | -0.64 | -0.39 | -0.64 | -0.39 | -0.64 |
| 2019 | -0.65 | -0.89 | -1.12 | -0.89 | -1.12 | -0.89 | -1.12 |
| 2020 | -1.46 | -1.47 | -1.61 | -1.47 | -1.61 | -1.47 | -1.61 |
| 2021 | 1.55 | 2.16 | 2.01 | 2.16 | 2.01 | 2.16 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -107% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.00% against 0.79%).
- Against the market: long side 0.55% a year (Sharpe 0.28), short side 0.23% (Sharpe 0.11; positive = its names lagged the market); long share 70%. Raw: long 8.44%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.76% | 0.55 | 0.35 |
| mid | -13% | -0.11% | -0.07 | 0.33 |
| high | 17% | 0.13% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.061% | 7.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.055% | -7.0% | 2327 |
| TSLA@2010-06-29 | TSLA | -0.054% | -6.9% | 2478 |
| HEES@2006-01-31 | HEES | 0.051% | 6.4% | 2412 |
| MNK@2013-07-01 | MNK | -0.047% | -5.9% | 1302 |
| MOV@2004-01-02 | MOV | 0.046% | 5.9% | 2454 |
| AMD@2004-01-02 | AMD | -0.044% | -5.6% | 1532 |
| W@2014-10-02 | W | -0.044% | -5.6% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.044% | -5.5% | 903 |
| USNA@2004-01-02 | USNA | 0.043% | 5.5% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2552% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2549% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2005% | -2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00217 | 87.7% | 0.1901% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1771% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1771% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1717% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1529% | -1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00174 | 86.9% | -0.1515% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1465% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.19 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **56,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
