# r2_fq49_owner_earnings_yield__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -130% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.27 |
| residual Sharpe after momentum and reversal | 0.41 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.39 |
| rank IC x 100 | 0.28 | 0.35 |
| IC t-stat | 2.49 | 2.97 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.80 |
| Sharpe, gross, best-net half-life | 0.24 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.41** | -0.32 | 0.03 | 0.16 |
| unsmoothed (h0) | 0.24 | 0.41 | -0.32 | 0.03 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.41 | 0.01 | 0.03 | -0.17 | -0.38 | -0.03 | -0.40 | 0.14 | 0.36 | 0.39 | 0.65 | 0.41 | -0.33 | 0.61 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.24 | 0.01% | 0.62% | 4.9% |
| 2 | -0.12 | 0.08 | -0.41% | 0.44% | 3.5% |
| 5 | -0.21 | -0.03 | -0.77% | 0.39% | 3.1% |
| 10 | -0.29 | -0.12 | -1.04% | 0.37% | 2.9% |
| 20 | -0.35 | -0.19 | -1.26% | 0.34% | 2.7% |
| 40 | -0.40 | -0.24 | -1.44% | 0.33% | 2.6% |
| 60 | -0.41 | -0.25 | -1.47% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.24 | 0.22 | 0.20 | 0.18 | 0.19 | 0.17 | 0.17 | 0.17 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.80 | 1.32 | 1.80 | 1.32 | 1.80 | 1.32 |
| 2013 | 0.68 | 0.88 | 0.46 | 0.88 | 0.46 | 0.88 | 0.46 |
| 2014 | 0.38 | -0.09 | -0.44 | -0.09 | -0.44 | -0.09 | -0.44 |
| 2015 | 0.21 | 0.26 | 0.00 | 0.26 | 0.00 | 0.26 | 0.00 |
| 2016 | 0.99 | 2.93 | 2.66 | 2.93 | 2.66 | 2.93 | 2.66 |
| 2017 | -0.11 | -1.82 | -2.10 | -1.82 | -2.10 | -1.82 | -2.10 |
| 2018 | -0.15 | -0.46 | -0.72 | -0.46 | -0.72 | -0.46 | -0.72 |
| 2019 | -0.26 | -1.06 | -1.32 | -1.06 | -1.32 | -1.06 | -1.32 |
| 2020 | -0.63 | -1.15 | -1.31 | -1.15 | -1.31 | -1.15 | -1.31 |
| 2021 | 1.02 | 2.42 | 2.23 | 2.42 | 2.23 | 2.42 | 2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -130% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.24% against 0.88%).
- Against the market: long side 0.92% a year (Sharpe 0.32), short side -0.04% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 8.80%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 1.06% | 0.41 | 0.68 |
| mid | -21% | -0.18% | -0.12 | 0.32 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.109% | -12.4% | 1395 |
| HEES@2006-01-31 | HEES | 0.107% | 12.2% | 2411 |
| MOV@2004-01-02 | MOV | 0.102% | 11.6% | 2454 |
| USNA@2004-01-02 | USNA | 0.090% | 10.2% | 2466 |
| ITCI@2014-01-31 | ITCI | -0.082% | -9.4% | 1395 |
| ACOR@2006-02-10 | ACOR | -0.077% | -8.7% | 1867 |
| HRIw@2016-06-20 | HRI | 0.076% | 8.7% | 1104 |
| CPS@2013-10-17 | CPS | -0.070% | -7.9% | 1421 |
| AMRC@2010-07-22 | AMRC | -0.069% | -7.8% | 441 |
| GBX@2004-01-02 | GBX | 0.068% | 7.8% | 1955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00204 | 230.9% | -0.4706% | -5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00265 | 168.1% | -0.4456% | -5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00465 | 87.7% | 0.4075% | 4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00321 | 112.4% | -0.3612% | -4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00183 | 193.5% | -0.3534% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00200 | 171.6% | -0.3428% | -3.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00384 | 86.9% | -0.3335% | -3.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00351 | 91.1% | 0.3194% | 3.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00250 | 124.5% | -0.3117% | -3.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2877% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.12 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **59,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
