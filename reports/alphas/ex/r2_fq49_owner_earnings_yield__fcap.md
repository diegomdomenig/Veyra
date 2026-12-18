# r2_fq49_owner_earnings_yield__fcap

As the main score with full capex instead of maintenance capex: an unlevered free-cash-flow yield after stock pay (variant d).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -221% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.18 |
| residual Sharpe after momentum and reversal | 0.34 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.27 |
| rank IC x 100 | 0.38 | 0.62 |
| IC t-stat | 2.38 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.54 |
| Sharpe, gross, best-net half-life | 0.16 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.34** | -0.35 | 0.05 | 0.23 |
| unsmoothed (h0) | 0.16 | 0.34 | -0.35 | 0.05 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | -0.44 | -0.02 | 0.06 | -0.16 | -0.46 | -0.05 | -0.47 | 0.11 | 0.40 | 0.40 | 0.66 | 0.43 | -0.36 | 0.71 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.16 | -0.20% | 0.46% | 3.7% |
| 2 | -0.14 | 0.04 | -0.47% | 0.35% | 2.8% |
| 5 | -0.21 | -0.03 | -0.68% | 0.32% | 2.5% |
| 10 | -0.25 | -0.08 | -0.83% | 0.31% | 2.4% |
| 20 | -0.29 | -0.12 | -0.94% | 0.29% | 2.3% |
| 40 | -0.32 | -0.16 | -1.05% | 0.29% | 2.3% |
| 60 | -0.33 | -0.16 | -1.07% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.33 | 0.30 | 0.28 | 0.27 | 0.25 | 0.24 | 0.24 | 0.22 | 0.21 | 0.22 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 1.70 | 1.17 | 1.70 | 1.17 | 1.70 | 1.17 |
| 2013 | 1.00 | 1.75 | 1.30 | 1.75 | 1.30 | 1.75 | 1.30 |
| 2014 | 0.93 | 0.39 | 0.06 | 0.39 | 0.06 | 0.39 | 0.06 |
| 2015 | 0.33 | 0.26 | -0.00 | 0.26 | -0.00 | 0.26 | -0.00 |
| 2016 | 1.30 | 2.46 | 2.20 | 2.46 | 2.20 | 2.46 | 2.20 |
| 2017 | 0.01 | -1.60 | -1.87 | -1.60 | -1.87 | -1.60 | -1.87 |
| 2018 | -0.25 | -0.68 | -0.94 | -0.68 | -0.94 | -0.68 | -0.94 |
| 2019 | -0.29 | -0.52 | -0.76 | -0.52 | -0.76 | -0.52 | -0.76 |
| 2020 | -1.47 | -1.69 | -1.82 | -1.69 | -1.82 | -1.69 | -1.82 |
| 2021 | 1.50 | 2.07 | 1.91 | 2.07 | 1.91 | 2.07 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -221% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.70% against 0.51%).
- Against the market: long side 0.27% a year (Sharpe 0.13), short side 0.24% (Sharpe 0.12; positive = its names lagged the market); long share 53%. Raw: long 8.15%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.66% | 0.47 | 0.35 |
| mid | -53% | -0.27% | -0.18 | 0.33 |
| high | 24% | 0.12% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.061% | -11.8% | 2478 |
| CD@2004-01-02 | CAR | 0.057% | 11.1% | 2517 |
| HEES@2006-01-31 | HEES | 0.054% | 10.5% | 2412 |
| AVII@2004-01-02 | SRPT | -0.052% | -10.1% | 2327 |
| MNK@2013-07-01 | MNK | -0.047% | -9.2% | 1302 |
| W@2014-10-02 | W | -0.047% | -9.1% | 1574 |
| MOV@2004-01-02 | MOV | 0.045% | 8.8% | 2454 |
| HOME@2016-08-04 |  | 0.044% | 8.6% | 665 |
| ABFS@2004-01-02 | ARCB | 0.044% | 8.6% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.042% | -8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2332% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00129 | 168.1% | -0.2166% | -4.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00223 | 87.7% | 0.1952% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1890% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1693% | -3.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00253 | -64.1% | 0.1619% | 3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1584% | -3.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00162 | 91.1% | 0.1473% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1460% | -2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00126 | 112.4% | -0.1421% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **57,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
