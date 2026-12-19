# r2_fq86_fscore__lvl

Level checks only: sum of checks 1, 2, 4 and 7 (positive NI, positive CFO, CFO > NI, no equity issued); missing 0.5.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -485% / 11% / -160% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.05 |
| residual Sharpe after momentum and reversal | 0.25 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.08 |
| rank IC x 100 | 0.36 | 0.80 |
| IC t-stat | 3.07 | 4.86 |
| P&L t-stat, gross, unsmoothed | 0.34 | -0.14 |
| Sharpe, gross, best-net half-life | 0.12 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.19 |
| best-net half-life | 0 | 0 |
| style R² | 0.67 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.25** | -0.17 | -0.00 | 0.10 |
| unsmoothed (h0) | 0.12 | 0.25 | -0.17 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.52 | 0.04 | 0.05 | -0.31 | -0.31 | 0.01 | -0.33 | 0.20 | 0.32 | 0.32 | 0.67 | 0.37 | -0.32 | 0.67 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.12 | -0.38% | 0.42% | 3.4% |
| 2 | -0.20 | 0.03 | -0.51% | 0.35% | 2.8% |
| 5 | -0.24 | -0.02 | -0.62% | 0.33% | 2.6% |
| 10 | -0.27 | -0.05 | -0.68% | 0.32% | 2.5% |
| 20 | -0.29 | -0.07 | -0.73% | 0.31% | 2.4% |
| 40 | -0.29 | -0.08 | -0.76% | 0.30% | 2.4% |
| 60 | -0.29 | -0.08 | -0.76% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.33 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.28 | 0.27 | 0.27 | 0.26 | 0.27 | 0.27 | 0.28 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.06 | -0.62 | -0.06 | -0.62 | -0.06 | -0.62 |
| 2013 | 0.50 | 0.11 | -0.39 | 0.11 | -0.39 | 0.11 | -0.39 |
| 2014 | 0.16 | -0.29 | -0.63 | -0.29 | -0.63 | -0.29 | -0.63 |
| 2015 | 0.03 | 0.21 | -0.07 | 0.21 | -0.07 | 0.21 | -0.07 |
| 2016 | 1.05 | 2.54 | 2.26 | 2.54 | 2.26 | 2.54 | 2.26 |
| 2017 | 0.45 | -1.01 | -1.33 | -1.01 | -1.33 | -1.01 | -1.33 |
| 2018 | 0.12 | -0.58 | -0.92 | -0.58 | -0.92 | -0.58 | -0.92 |
| 2019 | 0.16 | -0.13 | -0.43 | -0.13 | -0.43 | -0.13 | -0.43 |
| 2020 | -0.59 | -1.71 | -1.89 | -1.71 | -1.89 | -1.71 | -1.89 |
| 2021 | 1.42 | 2.18 | 1.98 | 2.18 | 1.98 | 2.18 | 1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -485% of the gross P&L (11% of the absolute contributions); top 10 names: -160%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.57% against 0.29%).
- Against the market: long side 0.25% a year (Sharpe 0.21), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 96%. Raw: long 8.13%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 269% | 0.79% | 0.65 | 0.34 |
| mid | -114% | -0.33% | -0.28 | 0.34 |
| high | -55% | -0.16% | -0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.056% | -19.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.055% | -18.7% | 2478 |
| AVII@2004-01-02 | SRPT | -0.050% | -17.0% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.050% | -16.9% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.046% | -15.5% | 2480 |
| CVNA@2017-04-28 | CVNA | -0.045% | -15.5% | 903 |
| EXAS@2004-01-02 | EXAS | -0.045% | -15.4% | 2469 |
| RUN@2015-08-05 | RUN | -0.044% | -14.9% | 1300 |
| REGN@2004-01-02 | REGN | -0.040% | -13.5% | 2517 |
| CDN@2004-01-02 | CDNS | -0.039% | -13.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2566% | -8.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1858% | -6.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1798% | -6.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1787% | -6.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00114 | 146.0% | 0.1665% | 5.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00110 | 151.2% | -0.1660% | -5.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1615% | -5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1417% | -4.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00152 | 86.9% | -0.1321% | -4.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00153 | 81.1% | -0.1242% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.15 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **82,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
