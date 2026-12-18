# r2_fq53_multiple_residual_quality__xvr

Rank of the main score less its fit on the ranks of the plain multiple, 1-month reversal and 12-1 momentum.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 12% / -5% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.13 |
| residual Sharpe after momentum and reversal | 0.42 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.09 |
| rank IC x 100 | -0.06 | -0.28 |
| IC t-stat | -0.60 | -2.28 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.41 |
| Sharpe, gross, best-net half-life | 0.18 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.19 |
| best-net half-life | 2 | 2 |
| style R² | 0.34 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.42** | -0.16 | 0.00 | 0.15 |
| unsmoothed (h0) | 0.25 | 0.42 | -0.16 | 0.00 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | -0.24 | -0.06 | 0.07 | 0.02 | -0.40 | 0.00 | -0.36 | -0.00 | 0.22 | 0.24 | 0.38 | 0.32 | -0.10 | 0.34 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.25 | -0.47% | 0.69% | 5.5% |
| 2 | -0.16 | 0.18 | -0.31% | 0.40% | 3.1% |
| 5 | -0.18 | 0.13 | -0.34% | 0.33% | 2.6% |
| 10 | -0.19 | 0.10 | -0.36% | 0.30% | 2.4% |
| 20 | -0.20 | 0.08 | -0.38% | 0.28% | 2.2% |
| 40 | -0.19 | 0.07 | -0.38% | 0.27% | 2.1% |
| 60 | -0.17 | 0.10 | -0.32% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.08 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.13 | -0.14 | -0.15 | -0.16 | -0.16 | -0.16 | -0.14 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.33 | -0.95 | -0.33 | -0.95 | -0.29 | -0.73 |
| 2013 | 0.38 | 1.46 | 0.79 | 1.46 | 0.79 | 1.32 | 0.85 |
| 2014 | 0.78 | 2.89 | 2.30 | 2.89 | 2.30 | 2.93 | 2.52 |
| 2015 | 0.03 | 1.01 | 0.33 | 1.01 | 0.33 | 0.93 | 0.46 |
| 2016 | 0.31 | 0.97 | 0.32 | 0.97 | 0.32 | 0.81 | 0.36 |
| 2017 | -0.14 | -0.25 | -0.81 | -0.25 | -0.81 | -0.48 | -0.87 |
| 2018 | -0.35 | -0.87 | -1.38 | -0.87 | -1.38 | -1.07 | -1.42 |
| 2019 | -0.79 | -1.14 | -1.62 | -1.14 | -1.62 | -1.21 | -1.54 |
| 2020 | -0.81 | -1.35 | -1.75 | -1.35 | -1.75 | -1.48 | -1.76 |
| 2021 | 0.29 | 1.51 | 1.14 | 1.51 | 1.14 | 1.59 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.46% against 0.47%).
- Against the market: long side 0.48% a year (Sharpe 0.40), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 8.36%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.14% | 0.15 | 0.31 |
| mid | 63% | 0.29% | 0.28 | 0.34 |
| high | 8% | 0.04% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.070% | -14.8% | 565 |
| CLVS@2011-11-16 | CLVS | 0.052% | 11.1% | 993 |
| CWEI@2004-01-02 |  | -0.045% | -9.7% | 1293 |
| RGEN@2004-01-02 | RGEN | -0.044% | -9.3% | 1911 |
| SZI@2004-05-12 | XPO | 0.043% | 9.2% | 2370 |
| KBH@2004-01-02 | KBH | 0.043% | 9.1% | 2517 |
| EPAM@2012-02-08 | EPAM | -0.042% | -8.9% | 2098 |
| DXCM@2005-04-14 | DXCM | -0.039% | -8.4% | 2479 |
| MED@2004-01-02 | MED | 0.039% | 8.3% | 2465 |
| ABFS@2004-01-02 | ARCB | 0.039% | 8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00160 | 172.2% | -0.2762% | -5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00178 | 151.2% | -0.2691% | -5.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00146 | 168.1% | 0.2446% | 5.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1969% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1879% | 4.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00207 | 87.0% | -0.1797% | -3.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00143 | 120.1% | -0.1721% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00113 | 146.0% | 0.1647% | 3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00135 | 99.8% | -0.1352% | -2.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00174 | 76.3% | -0.1332% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.06 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **67,755**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
