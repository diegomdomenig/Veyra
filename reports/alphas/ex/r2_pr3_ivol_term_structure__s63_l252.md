# r2_pr3_ivol_term_structure__s63_l252

Minus ln(iv_63 / iv_252 before it): a slow rise.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.24 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.17 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -685% / 13% / -576% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.00 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | -0.00 |
| residual Sharpe after momentum and reversal | -0.24 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.03 |
| rank IC x 100 | -0.09 | 0.18 |
| IC t-stat | -0.95 | 2.15 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.01 |
| Sharpe, gross, best-net half-life | -0.04 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.04 | **-0.24** | 0.19 | 0.01 | 0.17 |
| unsmoothed (h0) | -0.07 | -0.25 | 0.17 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.48 | -0.12 | 0.01 | 0.38 | 0.41 | -0.03 | 0.24 | -0.25 | -0.27 | -0.30 | -0.45 | -0.21 | 0.33 | 0.53 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.07 | -1.44% | 1.05% | 8.3% |
| 2 | -0.48 | -0.07 | -1.03% | 0.64% | 5.0% |
| 5 | -0.42 | -0.06 | -0.89% | 0.52% | 4.1% |
| 10 | -0.38 | -0.04 | -0.80% | 0.45% | 3.6% |
| 20 | -0.35 | -0.04 | -0.75% | 0.41% | 3.2% |
| 40 | -0.35 | -0.06 | -0.78% | 0.39% | 3.1% |
| 60 | -0.36 | -0.08 | -0.81% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.12 | -0.11 | -0.10 | -0.11 | -0.10 | -0.11 | -0.11 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.96 | -1.45 | -0.29 | -1.25 | -0.96 | -1.45 |
| 2013 | -0.05 | 0.77 | 0.29 | 0.06 | -0.88 | 0.77 | 0.29 |
| 2014 | -0.24 | -0.33 | -0.80 | -0.51 | -1.39 | -0.33 | -0.80 |
| 2015 | 0.01 | -0.34 | -0.64 | -0.51 | -1.14 | -0.34 | -0.64 |
| 2016 | -0.24 | -2.06 | -2.42 | -1.86 | -2.59 | -2.06 | -2.42 |
| 2017 | -0.01 | -0.24 | -0.66 | -0.04 | -0.82 | -0.24 | -0.66 |
| 2018 | 0.29 | 0.14 | -0.18 | 0.21 | -0.43 | 0.14 | -0.18 |
| 2019 | -0.21 | -0.59 | -1.04 | -0.96 | -1.88 | -0.59 | -1.04 |
| 2020 | 0.53 | 1.59 | 1.40 | 1.47 | 1.10 | 1.59 | 1.40 |
| 2021 | -0.69 | -0.45 | -0.71 | -0.36 | -0.82 | -0.45 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.04

- Top 1% of name-days: -685% of the gross P&L (13% of the absolute contributions); top 10 names: -576%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.35% against -0.09%).
- Against the market: long side 0.37% a year (Sharpe 0.30), short side -0.45% (Sharpe -0.40; positive = its names lagged the market); long share -528%. Raw: long 8.20%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 595% | -0.52% | -0.57 | 0.32 |
| mid | -47% | 0.04% | 0.04 | 0.34 |
| high | -448% | 0.39% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.097% | -110.9% | 985 |
| TSLA@2010-06-29 | TSLA | 0.064% | -73.2% | 2402 |
| NFLX@2004-01-02 | NFLX | 0.049% | -55.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.047% | -53.7% | 2328 |
| GDOT@2010-07-22 | GDOT | 0.046% | -52.6% | 2382 |
| OMI@2004-01-02 | OMI | 0.043% | -48.7% | 2367 |
| IDIX@2004-07-22 |  | 0.041% | -46.7% | 314 |
| ALNY@2004-05-28 | ALNY | 0.041% | -46.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.039% | -44.2% | 758 |
| DXCM@2005-04-14 | DXCM | 0.039% | -44.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00156 | 230.9% | 0.3607% | -41.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00155 | 229.0% | 0.3560% | -40.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00192 | 145.0% | 0.2778% | -31.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2226% | -25.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00332 | -64.0% | -0.2124% | 24.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00298 | 64.9% | 0.1935% | -22.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1785% | -20.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00306 | -57.8% | -0.1768% | 20.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00155 | 112.4% | 0.1744% | -19.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00199 | -81.4% | -0.1616% | 18.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -345% of the gross P&L (13% of the absolute contributions); top 10 names: -336%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.41% against -0.14%).
- Against the market: long side 0.33% a year (Sharpe 0.26), short side -0.48% (Sharpe -0.42; positive = its names lagged the market); long share -238%. Raw: long 8.17%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 438% | -0.62% | -0.67 | 0.32 |
| mid | 34% | -0.05% | -0.05 | 0.34 |
| high | -372% | 0.52% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.099% | -70.4% | 985 |
| TSLA@2010-06-29 | TSLA | 0.057% | -40.8% | 2402 |
| NFLX@2004-01-02 | NFLX | 0.046% | -32.9% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.046% | -32.5% | 758 |
| AMC@2013-12-18 | AMC | 0.046% | -32.3% | 1250 |
| AVII@2004-01-02 | SRPT | 0.042% | -29.6% | 2328 |
| GDOT@2010-07-22 | GDOT | 0.035% | -25.0% | 2382 |
| IDIX@2004-07-22 |  | 0.035% | -24.6% | 314 |
| ALNY@2004-05-28 | ALNY | 0.034% | -24.2% | 2517 |
| OMI@2004-01-02 | OMI | 0.034% | -24.0% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00130 | 229.0% | 0.2981% | -21.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00187 | 145.0% | 0.2708% | -19.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00150 | 168.1% | 0.2519% | -17.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2309% | -16.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00234 | 95.2% | 0.2230% | -15.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00294 | -64.0% | -0.1884% | 13.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00322 | -57.8% | -0.1862% | 13.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00278 | 64.9% | 0.1805% | -12.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00141 | 119.6% | -0.1687% | 12.0% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | 0.00327 | 49.8% | 0.1632% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.04 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
