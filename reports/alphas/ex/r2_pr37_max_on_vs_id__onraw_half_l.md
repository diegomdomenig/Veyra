# r2_pr37_max_on_vs_id__onraw_half_l

Minus overnight MAX in the more liquid half only.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.85 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.69 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 15% / 6% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.80% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.25 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.56 | 0.17 |
| residual Sharpe after momentum and reversal | 0.85 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.19 |
| rank IC x 100 | 0.06 | -0.04 |
| IC t-stat | 0.81 | -0.52 |
| P&L t-stat, gross, unsmoothed | 1.79 | 0.57 |
| Sharpe, gross, best-net half-life | 0.64 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.73 | **0.85** | -0.08 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.56 | 0.55 | -0.05 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.12 | -0.07 | 0.04 | 0.01 | 0.10 | -0.26 | 0.07 | 0.07 | -0.15 | -0.03 | -0.07 | -0.04 | -0.07 | 0.06 | 0.21 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.56 | -1.48% | 2.34% | 18.6% |
| 2 | -0.15 | 0.68 | -0.30% | 1.39% | 11.0% |
| 5 | 0.05 | 0.73 | 0.11% | 1.10% | 8.7% |
| 10 | 0.18 | 0.73 | 0.37% | 0.91% | 7.2% |
| 20 | 0.19 | 0.64 | 0.41% | 0.73% | 5.8% |
| 40 | 0.13 | 0.49 | 0.28% | 0.57% | 4.6% |
| 60 | 0.07 | 0.40 | 0.15% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.08 | 0.06 | 0.08 | 0.07 | 0.12 | 0.10 | 0.07 | 0.06 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 | 0.08 | 0.04 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.03 | 0.27 | 1.39 | -0.39 | 1.01 | 0.42 |
| 2013 | 0.13 | 0.96 | 0.19 | 1.37 | -0.52 | 0.81 | 0.18 |
| 2014 | 0.07 | 1.32 | 0.57 | 1.51 | -0.42 | 1.04 | 0.45 |
| 2015 | -0.03 | -0.43 | -1.27 | -0.11 | -1.91 | -0.59 | -1.28 |
| 2016 | -0.09 | 1.00 | 0.38 | 0.89 | -0.73 | 1.07 | 0.57 |
| 2017 | 0.15 | -0.33 | -1.07 | -0.71 | -2.54 | -0.37 | -0.91 |
| 2018 | 0.02 | 1.24 | 0.52 | 0.42 | -1.41 | 1.54 | 0.99 |
| 2019 | -0.31 | 1.53 | 0.76 | -1.59 | -3.38 | 1.98 | 1.34 |
| 2020 | 0.61 | 1.46 | 1.13 | 2.17 | 1.43 | 1.18 | 0.90 |
| 2021 | -0.17 | -0.12 | -0.51 | -0.59 | -1.50 | -0.51 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.73

- Top 1% of name-days: 53% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.41% against 1.53%).
- Against the market: long side 0.55% a year (Sharpe 0.25), short side 1.03% (Sharpe 0.49; positive = its names lagged the market); long share 35%. Raw: long 8.37%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.06 | 0.00 |
| mid | 53% | 0.81% | 0.67 | 0.36 |
| high | 47% | 0.72% | 0.45 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.126% | -8.3% | 2283 |
| PBYI@2012-10-19 | PBYI | 0.086% | 5.6% | 1950 |
| TDSC@2004-01-02 | DDD | -0.076% | -5.0% | 2433 |
| AVII@2004-01-02 | SRPT | 0.075% | 4.9% | 2327 |
| WFR@2004-01-02 | SUNE | 0.064% | 4.2% | 669 |
| ISIS@2004-01-02 | IONS | 0.058% | 3.8% | 2317 |
| STMP@2004-01-02 |  | 0.056% | 3.7% | 1476 |
| TLRY@2018-07-19 | TLRY | -0.050% | -3.2% | 586 |
| CVNA@2017-04-28 | CVNA | 0.046% | 3.0% | 889 |
| FCEL@2004-01-02 | FCEL | -0.046% | -3.0% | 272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00227 | 295.4% | 0.6715% | 4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00205 | 134.8% | -0.2769% | -1.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00441 | 46.8% | 0.2065% | 1.4% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | -0.00412 | -47.8% | 0.1970% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00211 | 92.7% | -0.1960% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00199 | 97.6% | -0.1942% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00180 | 103.9% | -0.1866% | -1.2% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00378 | 47.2% | -0.1784% | -1.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00270 | -66.0% | 0.1784% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00126 | 140.1% | 0.1763% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.08% against 1.11%).
- Against the market: long side 0.40% a year (Sharpe 0.18), short side 0.76% (Sharpe 0.35; positive = its names lagged the market); long share 34%. Raw: long 8.22%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.05 | 0.00 |
| mid | 39% | 0.43% | 0.39 | 0.35 |
| high | 61% | 0.68% | 0.45 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.093% | -8.3% | 2255 |
| TDSC@2004-01-02 | DDD | -0.067% | -6.0% | 1814 |
| OSTK@2004-01-02 | OSTK | -0.059% | -5.3% | 903 |
| PBYI@2012-10-19 | PBYI | 0.057% | 5.1% | 1310 |
| NOI@2004-01-02 | NOV | 0.046% | 4.1% | 2517 |
| WFR@2004-01-02 | SUNE | 0.045% | 4.1% | 669 |
| AMC@2013-12-18 | AMC | -0.045% | -4.1% | 579 |
| ET@2004-01-02 |  | 0.045% | 4.0% | 2216 |
| OCN@2004-01-02 | OCN | -0.045% | -4.0% | 809 |
| ARRY@2004-01-02 |  | -0.044% | -4.0% | 645 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00125 | 295.4% | 0.3686% | 3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00281 | 95.2% | -0.2675% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00227 | 103.9% | -0.2356% | -2.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00263 | 85.8% | -0.2260% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00203 | 97.6% | -0.1982% | -1.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00400 | 47.2% | -0.1887% | -1.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00293 | 62.5% | 0.1832% | 1.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00204 | 87.0% | 0.1772% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1738% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00154 | 112.2% | -0.1728% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.00 | 0.01 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **19,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
