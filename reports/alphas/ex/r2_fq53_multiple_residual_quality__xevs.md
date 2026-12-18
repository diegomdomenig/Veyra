# r2_fq53_multiple_residual_quality__xevs

Rank of the main score less its fit on the rank of the plain multiple (__ctrl_evs): what the quality adjustment adds at equal EV / revenue.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / -30% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.24 |
| residual Sharpe after momentum and reversal | 0.52 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.20 |
| rank IC x 100 | -0.14 | -0.34 |
| IC t-stat | -1.14 | -2.27 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.71 |
| Sharpe, gross, best-net half-life | 0.21 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.02 |
| best-net half-life | 2 | 0 |
| style R² | 0.51 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.52** | -0.29 | 0.07 | 0.36 |
| unsmoothed (h0) | 0.28 | 0.52 | -0.29 | 0.07 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.23 | -0.06 | 0.07 | 0.06 | -0.60 | -0.06 | -0.39 | -0.09 | 0.27 | 0.30 | 0.39 | 0.34 | -0.14 | 0.51 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.28 | -0.18% | 0.56% | 4.5% |
| 2 | -0.07 | 0.21 | -0.15% | 0.36% | 2.9% |
| 5 | -0.10 | 0.15 | -0.23% | 0.32% | 2.5% |
| 10 | -0.13 | 0.11 | -0.28% | 0.29% | 2.3% |
| 20 | -0.15 | 0.08 | -0.34% | 0.28% | 2.2% |
| 40 | -0.17 | 0.06 | -0.38% | 0.27% | 2.1% |
| 60 | -0.16 | 0.07 | -0.35% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.16 | -0.18 | -0.19 | -0.19 | -0.20 | -0.20 | -0.20 | -0.21 | -0.21 | -0.22 | -0.23 | -0.24 | -0.25 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.20 | -0.66 | -0.20 | -0.66 | -0.24 | -0.59 |
| 2013 | 0.30 | 1.07 | 0.53 | 1.07 | 0.53 | 0.97 | 0.56 |
| 2014 | 0.79 | 2.86 | 2.34 | 2.86 | 2.34 | 2.88 | 2.49 |
| 2015 | -0.14 | 0.61 | 0.04 | 0.61 | 0.04 | 0.55 | 0.13 |
| 2016 | 0.40 | 1.79 | 1.28 | 1.79 | 1.28 | 1.64 | 1.25 |
| 2017 | -0.26 | -0.54 | -0.98 | -0.54 | -0.98 | -0.71 | -1.04 |
| 2018 | -0.53 | -0.91 | -1.28 | -0.91 | -1.28 | -1.01 | -1.29 |
| 2019 | -0.70 | -0.42 | -0.73 | -0.42 | -0.73 | -0.41 | -0.64 |
| 2020 | -0.94 | -0.69 | -0.95 | -0.69 | -0.95 | -0.92 | -1.12 |
| 2021 | 0.09 | 1.22 | 0.96 | 1.22 | 0.96 | 1.23 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.64% against 0.63%).
- Against the market: long side 0.65% a year (Sharpe 0.50), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 8.54%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.24% | 0.26 | 0.31 |
| mid | 51% | 0.32% | 0.28 | 0.34 |
| high | 11% | 0.07% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.071% | -11.2% | 565 |
| CLVS@2011-11-16 | CLVS | 0.049% | 7.8% | 993 |
| RGEN@2004-01-02 | RGEN | -0.046% | -7.2% | 1911 |
| EPAM@2012-02-08 | EPAM | -0.045% | -7.2% | 2098 |
| CWEI@2004-01-02 |  | -0.044% | -7.0% | 1293 |
| KBH@2004-01-02 | KBH | 0.043% | 6.8% | 2517 |
| SZI@2004-05-12 | XPO | 0.042% | 6.7% | 2370 |
| DXCM@2005-04-14 | DXCM | -0.041% | -6.5% | 2479 |
| MPWR@2004-11-19 | MPWR | -0.041% | -6.4% | 2468 |
| TYL@2004-01-02 | TYL | -0.039% | -6.2% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00182 | 172.2% | -0.3129% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00167 | 151.2% | -0.2520% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00129 | 170.8% | 0.2210% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00118 | 168.1% | 0.1983% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1806% | 2.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00207 | 87.0% | -0.1798% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00141 | 120.1% | -0.1697% | -2.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00183 | 76.3% | -0.1399% | -2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00202 | 68.6% | -0.1389% | -2.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00152 | 86.9% | -0.1323% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.15 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **67,671**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
