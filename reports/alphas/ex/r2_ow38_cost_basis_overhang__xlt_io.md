# r2_ow38_cost_basis_overhang__xlt_io

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; z(IO x CGO), resid as __xlt.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 18% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.36% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.23 |
| residual Sharpe after momentum and reversal | 1.17 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.29 |
| rank IC x 100 | 0.15 | 0.26 |
| IC t-stat | 2.17 | 3.60 |
| P&L t-stat, gross, unsmoothed | 3.39 | 3.31 |
| Sharpe, gross, best-net half-life | 1.16 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.78 |
| best-net half-life | 5 | 2 |
| style R² | 0.13 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **1.17** | 0.07 | 0.04 | 0.03 |
| unsmoothed (h0) | 1.27 | 1.17 | 0.07 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | -0.06 | 0.14 | -0.14 | -0.18 | 0.14 | -0.02 | 0.14 | 0.11 | -0.17 | -0.11 | -0.07 | -0.12 | 0.09 | 0.13 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 1.27 | 1.00% | 1.05% | 8.3% |
| 2 | 0.78 | 1.22 | 1.38% | 0.54% | 4.3% |
| 5 | 0.78 | 1.16 | 1.36% | 0.42% | 3.3% |
| 10 | 0.76 | 1.11 | 1.30% | 0.36% | 2.9% |
| 20 | 0.72 | 1.05 | 1.22% | 0.32% | 2.6% |
| 40 | 0.69 | 1.01 | 1.16% | 0.30% | 2.4% |
| 60 | 0.65 | 0.97 | 1.08% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.16 | 0.15 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.13 | 0.13 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.21 | -0.73 | 0.21 | -0.73 | 0.17 | -0.33 |
| 2013 | 0.03 | 0.89 | 0.03 | 0.89 | 0.03 | 1.11 | 0.65 |
| 2014 | 0.28 | 2.66 | 1.69 | 2.66 | 1.69 | 2.77 | 2.26 |
| 2015 | -0.18 | 1.37 | 0.46 | 1.37 | 0.46 | 1.34 | 0.89 |
| 2016 | -0.03 | 2.58 | 1.73 | 2.58 | 1.73 | 2.51 | 2.08 |
| 2017 | -0.17 | -0.02 | -0.84 | -0.02 | -0.84 | 0.24 | -0.20 |
| 2018 | 0.22 | 1.35 | 0.54 | 1.35 | 0.54 | 1.65 | 1.22 |
| 2019 | 0.53 | 1.54 | 0.75 | 1.54 | 0.75 | 0.94 | 0.54 |
| 2020 | 0.46 | 2.54 | 1.98 | 2.54 | 1.98 | 1.70 | 1.36 |
| 2021 | 0.41 | -0.00 | -0.45 | -0.00 | -0.45 | 0.15 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 13% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.24% against 2.30%).
- Against the market: long side 1.83% a year (Sharpe 0.96), short side 0.47% (Sharpe 0.23; positive = its names lagged the market); long share 79%. Raw: long 9.71%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.72% | 0.54 | 0.34 |
| mid | 41% | 0.93% | 0.69 | 0.34 |
| high | 28% | 0.65% | 0.66 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.097% | 4.2% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.070% | -3.1% | 1315 |
| AMD@2004-01-02 | AMD | -0.066% | -2.9% | 1532 |
| ENDP@2004-01-02 | ENDP | 0.065% | 2.8% | 1948 |
| SGEN@2004-01-02 | SGEN | 0.062% | 2.7% | 2515 |
| CLVS@2011-11-16 | CLVS | 0.061% | 2.7% | 1562 |
| ARWR@2004-09-03 | ARWR | -0.061% | -2.7% | 1429 |
| CWEI@2004-01-02 |  | 0.061% | 2.7% | 1337 |
| BLUE@2013-06-19 | BLUE | -0.061% | -2.7% | 1394 |
| TDW@2004-01-02 | TDW | 0.060% | 2.6% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00200 | 230.9% | -0.4620% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00277 | 112.2% | 0.3107% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00266 | 108.0% | 0.2869% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00187 | 146.0% | 0.2724% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00151 | 171.6% | -0.2584% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00237 | 108.3% | 0.2568% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2517% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00215 | 114.4% | -0.2458% | -1.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00321 | 74.6% | 0.2393% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00160 | 145.0% | -0.2319% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **36,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
