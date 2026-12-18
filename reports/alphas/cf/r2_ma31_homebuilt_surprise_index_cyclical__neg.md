# r2_ma31_homebuilt_surprise_index_cyclical__neg

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: only on sessions with zESI < 0 (short the cyclical exposure after weak data; no position otherwise).

Family MA, catalogue idea MA31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.45 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.45 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 9% / 62% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0054 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -1.86% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.51 | -0.10 |
| residual Sharpe after momentum and reversal | -0.45 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.45 | -0.05 |
| rank IC x 100 | -0.46 | 0.33 |
| IC t-stat | -0.97 | 0.45 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.16 |
| Sharpe, gross, best-net half-life | -0.58 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.30 |
| best-net half-life | 60 | 0 |
| style R² | 0.59 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.45** | -0.16 | -0.03 | 0.12 |
| unsmoothed (h0) | -0.51 | -0.45 | -0.16 | -0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | 0.12 | 0.10 | 0.28 | 0.09 | -0.35 | 0.17 | -0.05 | -0.20 | -0.26 | -0.54 | -0.45 | -0.52 | 0.02 | 0.59 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.51 | -2.05% | 0.74% | 5.9% |
| 2 | -1.23 | -0.93 | -3.05% | 0.62% | 4.9% |
| 5 | -1.34 | -1.12 | -3.51% | 0.42% | 3.3% |
| 10 | -1.34 | -1.13 | -3.62% | 0.38% | 3.0% |
| 20 | -1.34 | -1.14 | -3.62% | 0.34% | 2.7% |
| 40 | -0.89 | -0.70 | -2.62% | 0.32% | 2.5% |
| 60 | -0.76 | -0.58 | -2.21% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.42 | -0.41 | -0.46 | -0.49 | -0.64 | -0.79 | -0.94 | -0.82 | -0.80 | -0.87 | -0.76 | -0.85 | -1.00 | -0.87 | -0.68 | -0.71 | -0.93 | -0.80 | -0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.29 | -0.51 | -0.83 | -0.51 | -0.83 | -0.79 | -0.98 |
| 2023 | -1.12 | -0.71 | -1.30 | -0.71 | -1.30 | -0.35 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: -25% of the gross P&L (9% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -1.03% against -1.19%).
- Against the market: long side -0.49% a year (Sharpe -0.46), short side -0.70% (Sharpe -0.40; positive = its names lagged the market); long share 41%. Raw: long -5.08%, short 3.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.26% | -0.28 | 0.15 |
| mid | 38% | -0.45% | -0.44 | 0.15 |
| high | 40% | -0.48% | -0.46 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.115% | 9.7% | 240 |
| NEO@2012-12-10 | NEO | -0.077% | 6.5% | 240 |
| FSLY@2019-05-17 | FSLY | -0.074% | 6.2% | 240 |
| TWOU@2014-03-28 | TWOU | -0.070% | 5.9% | 214 |
| PETQ@2017-07-21 | PETQ | -0.070% | 5.9% | 240 |
| GPAC@2015-10-29 | PRPL | -0.069% | 5.8% | 72 |
| TREE@2008-08-21 | TREE | -0.067% | 5.6% | 240 |
| NSTG@2013-06-26 | NSTG | -0.066% | 5.6% | 221 |
| EHTH@2006-10-13 | EHTH | -0.064% | 5.4% | 174 |
| PACB@2010-10-27 | PACB | -0.062% | 5.2% | 197 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00075 | 268.1% | -0.2008% | 8.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00070 | 118.4% | 0.0833% | -3.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00083 | 93.9% | -0.0780% | 3.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00057 | 135.8% | 0.0772% | -3.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00168 | 44.9% | 0.0755% | -3.2% |  |
| 2023-05-25 | MNDL@2013-06-12 | APPS | 0.00124 | -43.0% | -0.0534% | 2.3% |  |
| 2022-03-29 | NEO@2012-12-10 | NEO | 0.00164 | -29.8% | -0.0489% | 2.1% |  |
| 2023-05-04 | LMND@2020-07-02 | LMND | 0.00170 | 27.8% | 0.0472% | -2.0% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | 0.00114 | -40.2% | -0.0459% | 1.9% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00100 | -45.7% | -0.0456% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.61 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **5,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
