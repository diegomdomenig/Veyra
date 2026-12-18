# r2_fq49_owner_earnings_yield__all

As the main score over EV_all: enterprise value plus operating leases and pension liabilities (variant b).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -197% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.16 |
| residual Sharpe after momentum and reversal | 0.33 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.24 |
| rank IC x 100 | 0.36 | 0.59 |
| IC t-stat | 2.08 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.47 |
| Sharpe, gross, best-net half-life | 0.13 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.33** | -0.39 | 0.05 | 0.27 |
| unsmoothed (h0) | 0.13 | 0.33 | -0.39 | 0.05 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.43 | -0.02 | 0.06 | -0.15 | -0.49 | -0.05 | -0.48 | 0.10 | 0.42 | 0.42 | 0.67 | 0.44 | -0.36 | 0.74 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.13 | -0.29% | 0.48% | 3.8% |
| 2 | -0.16 | 0.01 | -0.56% | 0.36% | 2.8% |
| 5 | -0.23 | -0.06 | -0.78% | 0.33% | 2.6% |
| 10 | -0.27 | -0.11 | -0.93% | 0.31% | 2.4% |
| 20 | -0.30 | -0.15 | -1.05% | 0.30% | 2.4% |
| 40 | -0.34 | -0.18 | -1.16% | 0.29% | 2.3% |
| 60 | -0.34 | -0.18 | -1.16% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.28 | 0.25 | 0.24 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.42 | 0.92 | 1.42 | 0.92 | 1.42 | 0.92 |
| 2013 | 1.05 | 1.54 | 1.09 | 1.54 | 1.09 | 1.54 | 1.09 |
| 2014 | 0.98 | 0.35 | 0.02 | 0.35 | 0.02 | 0.35 | 0.02 |
| 2015 | 0.11 | -0.09 | -0.33 | -0.09 | -0.33 | -0.09 | -0.33 |
| 2016 | 1.39 | 2.65 | 2.39 | 2.65 | 2.39 | 2.65 | 2.39 |
| 2017 | 0.02 | -1.56 | -1.83 | -1.56 | -1.83 | -1.56 | -1.83 |
| 2018 | -0.21 | -0.61 | -0.86 | -0.61 | -0.86 | -0.61 | -0.86 |
| 2019 | -0.50 | -0.80 | -1.02 | -0.80 | -1.02 | -0.80 | -1.02 |
| 2020 | -1.46 | -1.59 | -1.72 | -1.59 | -1.72 | -1.59 | -1.72 |
| 2021 | 1.57 | 2.13 | 1.98 | 2.13 | 1.98 | 2.13 | 1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -197% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.65% against 0.44%).
- Against the market: long side 0.36% a year (Sharpe 0.18), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 82%. Raw: long 8.25%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 0.66% | 0.46 | 0.36 |
| mid | -55% | -0.24% | -0.15 | 0.33 |
| high | 7% | 0.03% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.060% | 13.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.059% | -13.4% | 2478 |
| HEES@2006-01-31 | HEES | 0.056% | 12.6% | 2412 |
| AVII@2004-01-02 | SRPT | -0.053% | -12.0% | 2327 |
| MOV@2004-01-02 | MOV | 0.048% | 10.9% | 2454 |
| MNK@2013-07-01 | MNK | -0.048% | -10.9% | 1302 |
| W@2014-10-02 | W | -0.044% | -9.9% | 1574 |
| USNA@2004-01-02 | USNA | 0.043% | 9.8% | 2466 |
| CVNA@2017-04-28 | CVNA | -0.043% | -9.7% | 903 |
| AMD@2004-01-02 | AMD | -0.041% | -9.3% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2355% | -5.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2251% | -5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00230 | 87.7% | 0.2016% | 4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1945% | -4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1719% | -3.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1666% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1598% | -3.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00171 | 86.9% | -0.1489% | -3.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1473% | -3.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00161 | 91.1% | 0.1462% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.21 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **56,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
