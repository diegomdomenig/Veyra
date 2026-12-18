# r2_fq49_owner_earnings_yield__xebit

Rank of the main score less its fit on the rank of EBIT / EV: owner earnings at equal accounting earnings yield.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.42 |
| residual Sharpe after momentum and reversal | 0.67 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.49 |
| rank IC x 100 | 0.32 | 0.46 |
| IC t-stat | 2.40 | 3.00 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.24 |
| Sharpe, gross, best-net half-life | 0.39 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.67** | -0.28 | -0.00 | 0.24 |
| unsmoothed (h0) | 0.39 | 0.67 | -0.28 | -0.00 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.38 | -0.02 | 0.06 | -0.16 | -0.48 | -0.00 | -0.53 | 0.09 | 0.39 | 0.40 | 0.56 | 0.41 | -0.36 | 0.63 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.39 | 0.26% | 0.50% | 4.0% |
| 2 | 0.02 | 0.25 | 0.05% | 0.36% | 2.9% |
| 5 | -0.05 | 0.18 | -0.12% | 0.33% | 2.6% |
| 10 | -0.09 | 0.13 | -0.23% | 0.31% | 2.5% |
| 20 | -0.13 | 0.08 | -0.33% | 0.30% | 2.3% |
| 40 | -0.18 | 0.03 | -0.46% | 0.28% | 2.3% |
| 60 | -0.20 | 0.01 | -0.51% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.26 | 0.23 | 0.22 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.16 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.31 | 0.72 | 1.31 | 0.72 | 1.31 | 0.72 |
| 2013 | 0.81 | 2.09 | 1.56 | 2.09 | 1.56 | 2.09 | 1.56 |
| 2014 | 0.93 | 1.17 | 0.73 | 1.17 | 0.73 | 1.17 | 0.73 |
| 2015 | -0.02 | -0.02 | -0.35 | -0.02 | -0.35 | -0.02 | -0.35 |
| 2016 | 1.11 | 2.89 | 2.57 | 2.89 | 2.57 | 2.89 | 2.57 |
| 2017 | 0.13 | -1.30 | -1.67 | -1.30 | -1.67 | -1.30 | -1.67 |
| 2018 | 0.22 | 0.22 | -0.14 | 0.22 | -0.14 | 0.22 | -0.14 |
| 2019 | -0.58 | -1.31 | -1.65 | -1.31 | -1.65 | -1.31 | -1.65 |
| 2020 | -1.06 | -1.46 | -1.66 | -1.46 | -1.66 | -1.46 | -1.66 |
| 2021 | 1.17 | 2.20 | 2.00 | 2.20 | 2.00 | 2.20 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.12% against 1.01%).
- Against the market: long side 0.61% a year (Sharpe 0.40), short side 0.40% (Sharpe 0.23; positive = its names lagged the market); long share 61%. Raw: long 8.50%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.66% | 0.55 | 0.37 |
| mid | 5% | 0.05% | 0.04 | 0.32 |
| high | 30% | 0.30% | 0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.064% | -6.4% | 1471 |
| MNK@2013-07-01 | MNK | -0.052% | -5.1% | 1302 |
| AMD@2004-01-02 | AMD | -0.048% | -4.8% | 1532 |
| MOV@2004-01-02 | MOV | 0.047% | 4.7% | 2454 |
| ABFS@2004-01-02 | ARCB | 0.047% | 4.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.047% | -4.7% | 2327 |
| NFLX@2004-01-02 | NFLX | -0.043% | -4.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.042% | -4.2% | 2468 |
| SGMS@2004-01-02 | SGMS | 0.041% | 4.0% | 2517 |
| GBX@2004-01-02 | GBX | 0.040% | 4.0% | 2164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00123 | 168.1% | -0.2061% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00217 | 87.7% | 0.1905% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00147 | 124.5% | -0.1833% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00159 | 112.4% | -0.1785% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1778% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1709% | -1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00182 | 83.0% | 0.1509% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1490% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00125 | 114.4% | 0.1425% | 1.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00162 | 86.9% | -0.1404% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.29 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **57,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
