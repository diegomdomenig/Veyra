# r2_pr58_liq_shock__to63_reg

As __to63 on 09:30-15:30 minute-bar dollar volume (no extended hours or auction).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.10 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.85 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.62 | 0.50 |
| residual Sharpe after momentum and reversal | 1.10 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.84 |
| rank IC x 100 | 0.10 | -0.05 |
| IC t-stat | 1.27 | -0.61 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.60 |
| Sharpe, gross, best-net half-life | 0.74 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **1.10** | -0.17 | -0.03 | 0.22 |
| unsmoothed (h0) | 0.62 | 0.84 | -0.14 | -0.00 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | -0.25 | 0.05 | -0.02 | 0.01 | -0.45 | 0.08 | -0.26 | 0.17 | 0.35 | 0.30 | 0.32 | 0.30 | -0.29 | 0.38 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.62 | 0.10% | 0.67% | 5.4% |
| 2 | 0.14 | 0.60 | 0.24% | 0.49% | 3.9% |
| 5 | 0.17 | 0.60 | 0.28% | 0.43% | 3.4% |
| 10 | 0.22 | 0.62 | 0.34% | 0.39% | 3.1% |
| 20 | 0.28 | 0.66 | 0.44% | 0.36% | 2.9% |
| 40 | 0.34 | 0.70 | 0.55% | 0.34% | 2.7% |
| 60 | 0.39 | 0.74 | 0.65% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.53 | 1.00 | 1.68 | 0.77 | 1.53 | 1.00 |
| 2013 | 0.14 | -0.40 | -0.92 | -0.21 | -1.06 | -0.40 | -0.92 |
| 2014 | 0.27 | 1.31 | 0.81 | 0.87 | 0.11 | 1.31 | 0.81 |
| 2015 | 0.06 | 0.04 | -0.25 | 0.33 | -0.20 | 0.04 | -0.25 |
| 2016 | 0.19 | 2.75 | 2.40 | 2.01 | 1.33 | 2.75 | 2.40 |
| 2017 | -0.05 | -0.34 | -0.82 | -0.58 | -1.44 | -0.34 | -0.82 |
| 2018 | -0.27 | 0.39 | -0.03 | 0.49 | -0.17 | 0.39 | -0.03 |
| 2019 | 0.03 | 0.75 | 0.31 | 0.47 | -0.33 | 0.75 | 0.31 |
| 2020 | -0.23 | 0.06 | -0.17 | 0.11 | -0.22 | 0.06 | -0.17 |
| 2021 | 0.54 | 1.82 | 1.52 | 1.53 | 1.13 | 1.82 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.24% against 1.23%).
- Against the market: long side 0.65% a year (Sharpe 0.64), short side 0.60% (Sharpe 0.59; positive = its names lagged the market); long share 52%. Raw: long 8.50%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.24% | -0.16 | 0.33 |
| mid | 80% | 0.98% | 0.88 | 0.34 |
| high | 40% | 0.49% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.063% | -5.1% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.041% | -3.4% | 2379 |
| IMGN@2004-01-02 | IMGN | 0.038% | 3.1% | 1073 |
| MGNX@2013-10-10 | MGNX | -0.038% | -3.1% | 1507 |
| STMP@2004-01-02 |  | -0.036% | -2.9% | 2302 |
| CLVS@2011-11-16 | CLVS | 0.034% | 2.7% | 1678 |
| ANGI@2011-11-17 | ANGI | 0.034% | 2.7% | 1524 |
| MRNA@2018-12-07 | MRNA | -0.033% | -2.7% | 290 |
| TKMR@2010-11-15 | ABUS | 0.033% | 2.7% | 203 |
| AERI@2013-10-25 | AERI | -0.032% | -2.6% | 1466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00169 | 230.9% | -0.3892% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00242 | 146.0% | -0.3533% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00130 | 168.1% | -0.2188% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00114 | 170.8% | -0.1950% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1717% | 1.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00237 | 67.6% | 0.1601% | 1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1587% | -1.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00192 | -81.4% | 0.1563% | 1.3% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00142 | 97.6% | 0.1387% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1338% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.09% against 1.03%).
- Against the market: long side 0.70% a year (Sharpe 0.71), short side 0.37% (Sharpe 0.37; positive = its names lagged the market); long share 66%. Raw: long 8.54%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.18% | -0.12 | 0.33 |
| mid | 58% | 0.60% | 0.64 | 0.34 |
| high | 59% | 0.61% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.041% | -4.0% | 2302 |
| DXPE@2004-01-02 | DXPE | 0.039% | 3.8% | 1926 |
| WRLD@2004-01-02 | WRLD | -0.037% | -3.6% | 2361 |
| TGI@2004-01-02 | TGI | 0.036% | 3.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.036% | -3.5% | 2093 |
| NFLX@2004-01-02 | NFLX | -0.035% | -3.4% | 2517 |
| WATT@2014-03-28 | WATT | -0.035% | -3.4% | 434 |
| MRNA@2018-12-07 | MRNA | -0.033% | -3.2% | 290 |
| SAM@2004-01-02 | SAM | -0.033% | -3.2% | 2380 |
| TSRO@2012-06-28 |  | 0.029% | 2.8% | 1172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00238 | 168.1% | -0.4001% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00158 | 146.0% | -0.2301% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2216% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00155 | 130.4% | 0.2016% | 2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00149 | 112.4% | -0.1674% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1620% | 1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00133 | 119.6% | 0.1592% | 1.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00131 | 92.8% | -0.1211% | -1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00141 | 83.0% | 0.1170% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1138% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.03 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **37,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
