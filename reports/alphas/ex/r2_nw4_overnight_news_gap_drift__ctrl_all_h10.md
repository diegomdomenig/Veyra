# r2_nw4_overnight_news_gap_drift__ctrl_all_h10

Control for __h10: as __ctrl_all held 10 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 13% / -75% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.24 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.97 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.07 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.07 |
| residual Sharpe after momentum and reversal | 0.24 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.07 |
| rank IC x 100 | -0.15 | -0.25 |
| IC t-stat | -2.24 | -2.78 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.26 |
| Sharpe, gross, best-net half-life | -0.20 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.24** | 0.05 | -0.13 | 0.10 |
| unsmoothed (h0) | 0.05 | 0.24 | 0.05 | -0.13 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.05 | -0.02 | 0.03 | 0.02 | 0.56 | 0.01 | 0.18 | 0.21 | -0.22 | -0.24 | -0.20 | -0.17 | 0.16 | 0.38 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 0.05 | -5.15% | 4.99% | 39.6% |
| 2 | -2.32 | -0.21 | -3.72% | 3.14% | 25.0% |
| 5 | -1.90 | -0.29 | -2.95% | 2.25% | 17.9% |
| 10 | -1.52 | -0.33 | -2.39% | 1.62% | 12.8% |
| 20 | -1.13 | -0.30 | -1.88% | 1.14% | 9.0% |
| 40 | -0.82 | -0.23 | -1.49% | 0.82% | 6.5% |
| 60 | -0.70 | -0.20 | -1.33% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.06 | -0.04 | 0.02 | 0.10 | 0.09 | 0.11 | 0.03 | 0.05 | 0.02 | 0.10 | -0.01 | -0.01 | 0.00 | 0.07 | -0.02 | -0.09 | -0.10 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.50 | -3.28 | 0.50 | -3.28 | -1.05 | -1.69 |
| 2013 | 0.20 | 3.72 | -0.33 | 3.72 | -0.33 | 0.40 | -0.29 |
| 2014 | -0.22 | 1.11 | -2.51 | 1.11 | -2.51 | -0.01 | -0.59 |
| 2015 | 0.05 | 0.81 | -2.45 | 0.81 | -2.45 | 1.55 | 1.15 |
| 2016 | -0.14 | -1.17 | -4.36 | -1.17 | -4.36 | -2.59 | -3.09 |
| 2017 | -0.25 | 0.29 | -3.25 | 0.29 | -3.25 | 1.09 | 0.51 |
| 2018 | -0.30 | -2.28 | -5.66 | -2.28 | -5.66 | -0.77 | -1.35 |
| 2019 | -0.01 | -0.65 | -4.27 | -0.65 | -4.27 | -1.69 | -2.20 |
| 2020 | -0.52 | -0.92 | -2.91 | -0.92 | -2.91 | -0.48 | -0.85 |
| 2021 | -0.20 | 0.66 | -1.99 | 0.66 | -1.99 | 1.38 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -44% of the gross P&L (13% of the absolute contributions); top 10 names: -75%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.09%).
- Against the market: long side -0.17% a year (Sharpe -0.16), short side 0.25% (Sharpe 0.22; positive = its names lagged the market); long share -219%. Raw: long 7.70%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 0.12% | 0.12 | 0.33 |
| mid | 93% | 0.08% | 0.08 | 0.33 |
| high | -131% | -0.11% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.045% | -52.5% | 544 |
| CONN@2004-01-02 | CONN | 0.044% | 50.9% | 1031 |
| RETA@2016-05-26 | RETA | 0.041% | 47.7% | 397 |
| HIBB@2004-01-02 | HIBB | -0.041% | -47.3% | 1268 |
| GIII@2004-01-02 | GIII | -0.041% | -47.0% | 1488 |
| BLUE@2013-06-19 | BLUE | 0.040% | 46.2% | 1121 |
| CLVS@2011-11-16 | CLVS | 0.040% | 46.1% | 1083 |
| CYTK@2004-04-29 | CYTK | -0.036% | -42.0% | 704 |
| HRTX@2014-01-23 | HRTX | -0.034% | -39.0% | 946 |
| SPPI@2004-01-02 | SPPI | -0.033% | -38.4% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00201 | 172.2% | -0.3457% | -40.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00331 | 95.2% | 0.3153% | 36.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00274 | -91.8% | -0.2518% | -29.3% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00357 | 61.6% | 0.2199% | 25.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00254 | 81.1% | -0.2062% | -24.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00234 | -85.4% | 0.1997% | 23.2% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00266 | 74.1% | -0.1974% | -22.9% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00379 | -49.5% | 0.1872% | 21.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00184 | 99.8% | -0.1832% | -21.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00351 | 51.7% | -0.1816% | -21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.07 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **42,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
