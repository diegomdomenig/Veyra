# r2_pr58_liq_shock__dv63_xpx

ln(mean dv over 63 sessions / over the 252 before) after removing the price trend.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.11 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.11 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.93 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 1.00 | 0.81 |
| residual Sharpe after momentum and reversal | 1.11 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.84 |
| rank IC x 100 | 0.23 | 0.03 |
| IC t-stat | 3.30 | 0.41 |
| P&L t-stat, gross, unsmoothed | 3.14 | 2.52 |
| Sharpe, gross, best-net half-life | 1.10 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.58 |
| best-net half-life | 60 | 40 |
| style R² | 0.21 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.10 | **1.11** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.00 | 1.05 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.06 | -0.08 | 0.07 | -0.03 | 0.07 | 0.05 | 0.06 | 0.01 | 0.36 | 0.08 | 0.06 | 0.03 | 0.08 | -0.04 | 0.21 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 1.00 | 0.57% | 0.67% | 5.3% |
| 2 | 0.49 | 0.99 | 0.71% | 0.49% | 3.9% |
| 5 | 0.54 | 1.02 | 0.78% | 0.43% | 3.4% |
| 10 | 0.60 | 1.05 | 0.84% | 0.40% | 3.1% |
| 20 | 0.63 | 1.07 | 0.88% | 0.36% | 2.9% |
| 40 | 0.67 | 1.09 | 0.94% | 0.34% | 2.7% |
| 60 | 0.69 | 1.10 | 0.98% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.25 | 0.26 | 0.25 | 0.26 | 0.26 | 0.26 | 0.27 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.66 | 0.20 | 1.05 | 0.23 | 0.66 | 0.20 |
| 2013 | 0.15 | 0.37 | -0.14 | -0.08 | -0.96 | 0.37 | -0.14 |
| 2014 | 0.32 | 1.54 | 1.10 | 1.40 | 0.68 | 1.54 | 1.10 |
| 2015 | 0.13 | -0.12 | -0.53 | 0.64 | -0.06 | -0.12 | -0.53 |
| 2016 | 0.20 | 1.92 | 1.45 | 1.55 | 0.82 | 1.92 | 1.45 |
| 2017 | 0.18 | 0.79 | 0.36 | 1.11 | 0.28 | 0.79 | 0.36 |
| 2018 | -0.00 | 0.88 | 0.44 | 0.94 | 0.23 | 0.88 | 0.44 |
| 2019 | 0.14 | 1.19 | 0.79 | 0.32 | -0.37 | 1.19 | 0.79 |
| 2020 | 0.22 | 1.84 | 1.46 | 1.17 | 0.68 | 1.84 | 1.46 |
| 2021 | 0.75 | 1.57 | 1.26 | 1.61 | 1.24 | 1.57 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.10

- Top 1% of name-days: -2% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.51% against 1.56%).
- Against the market: long side 0.56% a year (Sharpe 0.62), short side 1.02% (Sharpe 0.96; positive = its names lagged the market); long share 35%. Raw: long 8.41%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.08% | -0.06 | 0.36 |
| mid | 67% | 1.04% | 0.86 | 0.35 |
| high | 38% | 0.60% | 0.74 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.058% | 3.7% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.057% | -3.6% | 2517 |
| UBNT@2011-10-14 | UI | -0.043% | -2.8% | 2307 |
| AEGR@2010-10-22 | AEGR | 0.039% | 2.5% | 817 |
| ICPT@2012-10-11 | ICPT | 0.039% | 2.5% | 2014 |
| WRLD@2004-01-02 | WRLD | -0.037% | -2.3% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.036% | -2.3% | 1151 |
| TRWH@2019-03-29 | BALY | -0.035% | -2.3% | 442 |
| FLGT@2016-09-29 | FLGT | 0.035% | 2.2% | 442 |
| TLRY@2018-07-19 | TLRY | 0.034% | 2.2% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 230.9% | -0.3357% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00119 | 281.1% | 0.3345% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00142 | 168.1% | -0.2379% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00189 | 109.7% | -0.2077% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1574% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00161 | -81.4% | 0.1314% | 0.8% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1249% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1244% | 0.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00172 | 71.6% | -0.1234% | -0.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00142 | 86.9% | 0.1231% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.49% against 1.49%).
- Against the market: long side 0.61% a year (Sharpe 0.87), short side 0.93% (Sharpe 0.84; positive = its names lagged the market); long share 40%. Raw: long 8.44%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.08% | -0.06 | 0.36 |
| mid | 56% | 0.84% | 0.85 | 0.34 |
| high | 49% | 0.73% | 0.84 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 2.9% | 2285 |
| STMP@2004-01-02 |  | -0.035% | -2.3% | 2475 |
| TSRO@2012-06-28 |  | 0.033% | 2.3% | 1407 |
| NFLX@2004-01-02 | NFLX | -0.032% | -2.2% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.032% | -2.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.031% | -2.1% | 2328 |
| TGI@2004-01-02 | TGI | 0.027% | 1.8% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.026% | 1.7% | 2161 |
| GDOT@2010-07-22 | GDOT | -0.025% | -1.6% | 2517 |
| NTLA@2016-05-06 | NTLA | 0.024% | 1.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00164 | 168.1% | -0.2760% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2386% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1796% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1620% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1552% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1514% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00127 | 112.4% | -0.1429% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1211% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00107 | 109.7% | -0.1174% | -0.8% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00185 | -57.8% | 0.1070% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **37,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
