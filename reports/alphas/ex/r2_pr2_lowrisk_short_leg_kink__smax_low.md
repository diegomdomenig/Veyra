# r2_pr2_lowrisk_short_leg_kink__smax_low

Mirror: the bottom SMAX hinge (kink at 0.2): long the least lottery-like.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.41 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.27 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.26 |
| residual Sharpe after momentum and reversal | 0.41 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.24 |
| rank IC x 100 | 0.15 | -0.23 |
| IC t-stat | 1.23 | -2.13 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.77 |
| Sharpe, gross, best-net half-life | 0.56 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.15 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.57 | **0.41** | -0.11 | 0.24 | 0.20 |
| unsmoothed (h0) | 0.48 | 0.07 | -0.04 | 0.42 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.11 | -0.18 | -0.01 | 0.03 | 0.15 | -0.35 | -0.24 | -0.07 | -0.07 | 0.14 | 0.15 | 0.20 | 0.07 | -0.06 | 0.35 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.48 | -2.39% | 3.38% | 26.9% |
| 2 | -0.37 | 0.50 | -0.91% | 1.92% | 15.2% |
| 5 | -0.14 | 0.57 | -0.31% | 1.40% | 11.1% |
| 10 | -0.04 | 0.56 | -0.08% | 1.11% | 8.8% |
| 20 | -0.10 | 0.39 | -0.23% | 0.87% | 6.9% |
| 40 | -0.26 | 0.13 | -0.64% | 0.70% | 5.6% |
| 60 | -0.35 | -0.00 | -0.89% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.09 | 0.11 | 0.13 | 0.11 | 0.15 | 0.17 | 0.14 | 0.09 | 0.03 | 0.01 | 0.01 | 0.01 | 0.05 | 0.12 | 0.11 | 0.07 | 0.05 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.04 | -0.03 | 0.55 | -1.95 | 1.33 | 0.51 |
| 2013 | 0.19 | -1.58 | -2.55 | -0.91 | -3.29 | -1.57 | -2.31 |
| 2014 | 0.56 | 1.15 | 0.01 | 0.82 | -1.84 | 1.00 | 0.11 |
| 2015 | 0.20 | 0.98 | 0.04 | 0.26 | -2.12 | 1.12 | 0.39 |
| 2016 | 0.05 | 1.34 | 0.31 | 1.19 | -1.23 | 1.24 | 0.42 |
| 2017 | -0.06 | 0.20 | -0.89 | -0.25 | -2.77 | 0.19 | -0.64 |
| 2018 | -0.56 | -0.54 | -1.35 | -1.30 | -3.37 | -0.29 | -0.90 |
| 2019 | -0.34 | 1.01 | -0.01 | 0.67 | -1.84 | 0.80 | -0.02 |
| 2020 | 0.14 | 1.39 | 1.05 | 1.50 | 0.92 | 1.42 | 1.09 |
| 2021 | 0.87 | 0.31 | -0.36 | 0.53 | -1.02 | 0.10 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.57

- Top 1% of name-days: 131% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.36% against 1.34%).
- Against the market: long side 1.26% a year (Sharpe 0.61), short side 0.15% (Sharpe 0.12; positive = its names lagged the market); long share 89%. Raw: long 9.03%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.50% | 0.44 | 0.34 |
| mid | 48% | 0.64% | 0.57 | 0.34 |
| high | 15% | 0.20% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.044% | 3.3% | 1780 |
| LXU@2004-01-02 | LXU | -0.042% | -3.1% | 1571 |
| SGMS@2004-01-02 | SGMS | 0.041% | 3.1% | 2517 |
| WTW@2004-01-02 | WW | -0.041% | -3.0% | 2411 |
| VSTO@2015-02-10 | VSTO | 0.037% | 2.8% | 1445 |
| TDSC@2004-01-02 | DDD | -0.037% | -2.7% | 2434 |
| SGMO@2004-01-02 | SGMO | 0.036% | 2.7% | 1803 |
| IDIX@2004-07-22 |  | -0.036% | -2.7% | 314 |
| BOOT@2014-10-30 | BOOT | -0.035% | -2.6% | 1425 |
| SRNE@2013-10-25 | SRNE | 0.034% | 2.5% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00160 | 188.8% | 0.3025% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00168 | 171.6% | 0.2881% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00146 | 151.2% | 0.2207% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2193% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00148 | 146.0% | -0.2156% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00161 | 130.4% | 0.2095% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00157 | 124.5% | 0.1949% | 1.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00074 | 229.0% | -0.1700% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00171 | 95.2% | -0.1629% | -1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00201 | 78.6% | 0.1581% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 164% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.30% against 1.25%).
- Against the market: long side 1.28% a year (Sharpe 0.49), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.06%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.27% | 0.23 | 0.34 |
| mid | 58% | 0.73% | 0.64 | 0.34 |
| high | 20% | 0.25% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.044% | -3.5% | 2411 |
| CENX@2004-01-02 | CENX | 0.040% | 3.2% | 2078 |
| SGMO@2004-01-02 | SGMO | 0.038% | 3.1% | 1803 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.9% | 1780 |
| BOOT@2014-10-30 | BOOT | -0.036% | -2.9% | 1425 |
| SHAK@2015-01-30 | SHAK | -0.034% | -2.8% | 1445 |
| EVH@2015-06-05 | EVH | -0.034% | -2.7% | 1254 |
| LXU@2004-01-02 | LXU | -0.033% | -2.7% | 1571 |
| SRNE@2013-10-25 | SRNE | 0.033% | 2.6% | 839 |
| ARCT@2017-11-16 | ARCT | -0.030% | -2.4% | 311 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00125 | 295.4% | -0.3691% | -3.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00116 | 188.8% | 0.2186% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00126 | 171.6% | 0.2165% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1907% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00144 | 121.7% | 0.1753% | 1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00167 | 99.8% | 0.1667% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00098 | 151.2% | 0.1484% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1435% | 1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00171 | 83.0% | 0.1417% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00172 | -81.4% | -0.1397% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.08 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **2,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
