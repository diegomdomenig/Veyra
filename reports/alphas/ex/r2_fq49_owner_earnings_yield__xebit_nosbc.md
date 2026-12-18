# r2_fq49_owner_earnings_yield__xebit_nosbc

Rank of the yield without the stock-pay charge (__nosbc) less its fit on the rank of EBIT / EV.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.52 |
| residual Sharpe after momentum and reversal | 0.82 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.59 |
| rank IC x 100 | 0.32 | 0.40 |
| IC t-stat | 2.42 | 2.67 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.53 |
| Sharpe, gross, best-net half-life | 0.51 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.82** | -0.29 | 0.00 | 0.27 |
| unsmoothed (h0) | 0.51 | 0.82 | -0.29 | 0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.38 | -0.01 | 0.07 | -0.13 | -0.51 | -0.01 | -0.52 | 0.08 | 0.36 | 0.38 | 0.56 | 0.38 | -0.34 | 0.62 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.51 | 0.56% | 0.51% | 4.0% |
| 2 | 0.13 | 0.37 | 0.34% | 0.36% | 2.9% |
| 5 | 0.06 | 0.29 | 0.16% | 0.33% | 2.6% |
| 10 | 0.02 | 0.24 | 0.06% | 0.31% | 2.5% |
| 20 | -0.02 | 0.20 | -0.04% | 0.29% | 2.3% |
| 40 | -0.06 | 0.15 | -0.14% | 0.28% | 2.2% |
| 60 | -0.07 | 0.14 | -0.18% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.26 | 0.23 | 0.21 | 0.20 | 0.19 | 0.17 | 0.17 | 0.16 | 0.15 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.02 | 0.47 | 1.02 | 0.47 | 1.02 | 0.47 |
| 2013 | 0.75 | 2.14 | 1.61 | 2.14 | 1.61 | 2.14 | 1.61 |
| 2014 | 1.13 | 1.81 | 1.37 | 1.81 | 1.37 | 1.81 | 1.37 |
| 2015 | 0.03 | 0.23 | -0.11 | 0.23 | -0.11 | 0.23 | -0.11 |
| 2016 | 1.11 | 3.15 | 2.81 | 3.15 | 2.81 | 3.15 | 2.81 |
| 2017 | 0.17 | -1.16 | -1.54 | -1.16 | -1.54 | -1.16 | -1.54 |
| 2018 | 0.29 | 0.50 | 0.14 | 0.50 | 0.14 | 0.50 | 0.14 |
| 2019 | -0.70 | -1.46 | -1.80 | -1.46 | -1.80 | -1.46 | -1.80 |
| 2020 | -1.04 | -1.32 | -1.52 | -1.32 | -1.52 | -1.32 | -1.52 |
| 2021 | 1.11 | 2.22 | 2.02 | 2.22 | 2.02 | 2.22 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -28% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.46% against 1.32%).
- Against the market: long side 0.76% a year (Sharpe 0.52), short side 0.56% (Sharpe 0.31; positive = its names lagged the market); long share 58%. Raw: long 8.65%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.74% | 0.64 | 0.36 |
| mid | 13% | 0.17% | 0.14 | 0.33 |
| high | 31% | 0.41% | 0.40 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.062% | -4.7% | 1471 |
| AMD@2004-01-02 | AMD | -0.054% | -4.1% | 1532 |
| MNK@2013-07-01 | MNK | -0.052% | -3.9% | 1302 |
| AVII@2004-01-02 | SRPT | -0.051% | -3.8% | 2327 |
| ABFS@2004-01-02 | ARCB | 0.048% | 3.7% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.046% | -3.5% | 2468 |
| MOV@2004-01-02 | MOV | 0.046% | 3.5% | 2454 |
| GBX@2004-01-02 | GBX | 0.038% | 2.9% | 2164 |
| SYNA@2004-01-02 | SYNA | 0.037% | 2.8% | 2443 |
| FTNT@2009-11-18 | FTNT | 0.036% | 2.8% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2515% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1992% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00155 | 124.5% | -0.1931% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00209 | 87.7% | 0.1830% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00163 | 112.4% | -0.1830% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1811% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1741% | -1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00172 | 86.9% | -0.1496% | -1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00177 | 83.0% | 0.1470% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1344% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.27 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **58,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
