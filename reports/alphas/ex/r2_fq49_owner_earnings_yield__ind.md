# r2_fq49_owner_earnings_yield__ind

The main score minus its 2-digit-SIC median that session (variant e).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -386% / 12% / -58% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.12 |
| residual Sharpe after momentum and reversal | 0.29 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.23 |
| rank IC x 100 | 0.38 | 0.60 |
| IC t-stat | 2.34 | 3.08 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.36 |
| Sharpe, gross, best-net half-life | 0.11 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.29** | -0.39 | 0.06 | 0.25 |
| unsmoothed (h0) | 0.11 | 0.29 | -0.39 | 0.06 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.42 | -0.01 | 0.06 | -0.15 | -0.47 | -0.06 | -0.47 | 0.11 | 0.41 | 0.44 | 0.68 | 0.45 | -0.36 | 0.74 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.11 | -0.38% | 0.50% | 4.0% |
| 2 | -0.17 | 0.01 | -0.59% | 0.36% | 2.9% |
| 5 | -0.22 | -0.05 | -0.76% | 0.33% | 2.6% |
| 10 | -0.25 | -0.09 | -0.88% | 0.31% | 2.5% |
| 20 | -0.28 | -0.13 | -0.99% | 0.30% | 2.4% |
| 40 | -0.31 | -0.16 | -1.09% | 0.29% | 2.3% |
| 60 | -0.31 | -0.16 | -1.09% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.33 | 0.30 | 0.28 | 0.27 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.21 | 0.21 | 0.20 | 0.19 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.58 | 0.09 | 0.58 | 0.09 | 0.58 | 0.09 |
| 2013 | 1.08 | 1.89 | 1.44 | 1.89 | 1.44 | 1.89 | 1.44 |
| 2014 | 0.95 | 0.04 | -0.28 | 0.04 | -0.28 | 0.04 | -0.28 |
| 2015 | 0.13 | -0.30 | -0.53 | -0.30 | -0.53 | -0.30 | -0.53 |
| 2016 | 1.36 | 2.43 | 2.19 | 2.43 | 2.19 | 2.43 | 2.19 |
| 2017 | 0.04 | -1.47 | -1.72 | -1.47 | -1.72 | -1.47 | -1.72 |
| 2018 | -0.06 | -0.65 | -0.89 | -0.65 | -0.89 | -0.65 | -0.89 |
| 2019 | -0.43 | -0.78 | -0.99 | -0.78 | -0.99 | -0.78 | -0.99 |
| 2020 | -1.20 | -1.40 | -1.54 | -1.40 | -1.54 | -1.40 | -1.54 |
| 2021 | 1.48 | 2.18 | 2.02 | 2.18 | 2.02 | 2.18 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -386% of the gross P&L (12% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.66% against 0.37%).
- Against the market: long side 0.30% a year (Sharpe 0.14), short side 0.07% (Sharpe 0.03; positive = its names lagged the market); long share 81%. Raw: long 8.18%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 191% | 0.71% | 0.45 | 0.35 |
| mid | -103% | -0.38% | -0.24 | 0.33 |
| high | 12% | 0.05% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.067% | -18.1% | 2327 |
| TSLA@2010-06-29 | TSLA | -0.052% | -14.1% | 2478 |
| ALNY@2004-05-28 | ALNY | -0.051% | -13.8% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.051% | -13.7% | 1595 |
| HEES@2006-01-31 | HEES | 0.048% | 12.9% | 2412 |
| CD@2004-01-02 | CAR | 0.047% | 12.6% | 2517 |
| WLL@2004-01-02 | WLL | -0.046% | -12.4% | 2077 |
| NKTR@2004-01-02 | NKTR | -0.041% | -11.0% | 2474 |
| MNK@2013-07-01 | MNK | -0.040% | -10.9% | 1302 |
| MOV@2004-01-02 | MOV | 0.040% | 10.7% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3082% | -8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00142 | 171.6% | -0.2439% | -6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2387% | -6.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2296% | -6.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00096 | 199.7% | -0.1920% | -5.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00130 | 146.0% | 0.1901% | 5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1819% | -4.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00195 | 87.7% | 0.1707% | 4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1682% | -4.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00173 | 91.1% | 0.1574% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **57,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
