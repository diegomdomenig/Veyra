# r2_fl78_lockup_predrift__fo90_span

FL78 follow-on lock-up (adapted to members): -1 from 10 sessions before X' to 9 after = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN; post hoc.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -164% / 49% / 1% |
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.97 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 10.9% |
| cost-model cost a year | 5.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.47% / 2.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.35 |
| residual Sharpe after momentum and reversal | 0.49 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.44 |
| rank IC x 100 | -0.56 | -0.30 |
| IC t-stat | -2.97 | -1.84 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.17 |
| Sharpe, gross, best-net half-life | 0.33 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.05 |
| best-net half-life | 2 | 2 |
| style R² | 0.15 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.49** | -0.32 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.35 | 0.49 | -0.32 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.19 | 0.08 | -0.05 | -0.13 | -0.32 | 0.06 | -0.13 | 0.01 | 0.13 | 0.16 | 0.22 | 0.15 | -0.10 | 0.15 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.35 | -0.53% | 2.07% | 16.4% |
| 2 | -0.01 | 0.33 | -0.03% | 1.38% | 10.9% |
| 5 | -0.07 | 0.24 | -0.29% | 1.08% | 8.5% |
| 10 | -0.20 | 0.07 | -0.80% | 0.84% | 6.7% |
| 20 | -0.26 | -0.02 | -0.95% | 0.64% | 5.1% |
| 40 | -0.22 | 0.00 | -0.75% | 0.51% | 4.0% |
| 60 | -0.16 | 0.04 | -0.56% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.61 | -0.53 | -0.49 | -0.47 | -0.42 | -0.46 | -0.52 | -0.50 | -0.51 | -0.53 | -0.49 | -0.52 | -0.44 | -0.46 | -0.43 | -0.46 | -0.43 | -0.52 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.83 | 0.15 | -0.42 | 0.15 | -0.42 | 0.04 | -0.40 |
| 2013 | -0.90 | -0.02 | -0.55 | -0.02 | -0.55 | 0.23 | -0.15 |
| 2014 | -1.24 | 0.92 | 0.36 | 0.92 | 0.36 | 0.68 | 0.26 |
| 2015 | -0.32 | 0.23 | -0.25 | 0.23 | -0.25 | -0.06 | -0.42 |
| 2016 | -0.84 | 0.84 | 0.36 | 0.84 | 0.36 | 0.72 | 0.37 |
| 2017 | -0.96 | 0.13 | -0.44 | 0.13 | -0.44 | -0.22 | -0.62 |
| 2018 | 0.56 | 1.32 | 0.88 | 1.32 | 0.88 | 0.75 | 0.41 |
| 2019 | 0.71 | -0.64 | -1.06 | -0.64 | -1.06 | -0.56 | -0.90 |
| 2020 | -0.04 | 0.08 | -0.23 | 0.08 | -0.23 | 0.38 | 0.16 |
| 2021 | -1.72 | 0.80 | 0.38 | 0.80 | 0.38 | 1.29 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: -164% of the gross P&L (49% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.01% against 1.79%).
- Against the market: long side -0.41% a year (Sharpe -0.15), short side 2.18% (Sharpe 0.35; positive = its names lagged the market); long share -23%. Raw: long 7.46%, short -5.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 2.10% | 0.70 | 0.27 |
| mid | 42% | 0.75% | 0.21 | 0.37 |
| high | -60% | -1.07% | -0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | -0.358% | -20.0% | 274 |
| GCA@2005-09-23 | EVRI | 0.280% | 15.7% | 1070 |
| AER@2006-11-21 | AER | 0.246% | 13.7% | 2517 |
| AVII@2004-01-02 | SRPT | 0.243% | 13.6% | 2328 |
| EPZM@2013-05-31 | EPZM | -0.227% | -12.7% | 1784 |
| RVNC@2014-02-06 | RVNC | 0.208% | 11.6% | 1510 |
| MJES@2005-01-26 | PTE | 0.206% | 11.5% | 272 |
| CLVS@2011-11-16 | CLVS | -0.196% | -11.0% | 1913 |
| RARE@2014-01-31 | RARE | -0.194% | -10.9% | 1742 |
| AVXS@2016-02-11 |  | -0.185% | -10.4% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.03525 | 101.1% | -3.5640% | -20.0% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.04005 | -54.9% | 2.1968% | 12.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.02264 | 86.9% | -1.9669% | -11.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02307 | 81.6% | -1.8822% | -10.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01741 | 95.9% | -1.6700% | -9.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.01413 | 87.3% | -1.2336% | -6.9% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.03205 | 34.5% | -1.1045% | -6.2% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.02659 | -39.7% | 1.0548% | 5.9% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.01626 | 61.9% | -1.0068% | -5.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01649 | -60.5% | 0.9983% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.45 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **69,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
