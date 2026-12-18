# r2_nw8_soft_news_reversal__ctrl_nonews_hold21_vsall

Control for the hold-21 books: NONEWS moves (|z[k]| >= 1) held 21, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.87% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.71 |
| residual Sharpe after momentum and reversal | 0.56 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.75 |
| rank IC x 100 | 0.16 | 0.26 |
| IC t-stat | 1.65 | 2.21 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.05 |
| Sharpe, gross, best-net half-life | 0.78 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.46 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.56** | -0.00 | 0.47 | 0.71 |
| unsmoothed (h0) | 0.96 | 0.56 | -0.00 | 0.47 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.32 | 0.07 | -0.11 | 0.08 | 0.27 | -0.21 | -0.55 | -0.02 | -0.26 | 0.14 | 0.23 | 0.16 | 0.14 | 0.01 | 0.46 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.96 | -2.52% | 4.29% | 34.0% |
| 2 | -0.41 | 0.95 | -0.90% | 2.74% | 21.7% |
| 5 | -0.22 | 0.84 | -0.48% | 2.05% | 16.3% |
| 10 | -0.09 | 0.78 | -0.18% | 1.60% | 12.7% |
| 20 | -0.11 | 0.58 | -0.24% | 1.22% | 9.7% |
| 40 | -0.24 | 0.29 | -0.54% | 0.93% | 7.4% |
| 60 | -0.31 | 0.14 | -0.72% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.21 | 0.20 | 0.04 | 0.05 | 0.08 | 0.05 | 0.06 | 0.01 | 0.09 | 0.16 | 0.13 | 0.06 | 0.01 | 0.06 | 0.10 | 0.12 | 0.10 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.65 | -1.48 | 2.65 | -1.48 | 1.24 | -0.10 |
| 2013 | -0.07 | -0.06 | -4.70 | -0.06 | -4.70 | -0.14 | -1.75 |
| 2014 | -0.32 | -1.22 | -4.20 | -1.22 | -4.20 | -1.24 | -2.30 |
| 2015 | 0.09 | 0.65 | -2.29 | 0.65 | -2.29 | 0.08 | -0.90 |
| 2016 | 0.04 | 0.60 | -2.38 | 0.60 | -2.38 | 1.22 | 0.09 |
| 2017 | 0.40 | 1.28 | -2.20 | 1.28 | -2.20 | 0.96 | -0.28 |
| 2018 | 0.30 | 1.91 | -1.69 | 1.91 | -1.69 | 0.58 | -0.68 |
| 2019 | 0.03 | 0.66 | -2.23 | 0.66 | -2.23 | 1.45 | 0.44 |
| 2020 | 0.51 | 1.85 | 0.91 | 1.85 | 0.91 | 1.35 | 0.93 |
| 2021 | 0.19 | 1.41 | -0.58 | 1.41 | -0.58 | 1.95 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.03% against 2.02%).
- Against the market: long side 1.00% a year (Sharpe 0.91), short side 1.04% (Sharpe 0.96; positive = its names lagged the market); long share 49%. Raw: long 8.86%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.52% | 0.58 | 0.34 |
| mid | 34% | 0.68% | 0.68 | 0.34 |
| high | 41% | 0.82% | 1.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.043% | -2.1% | 1340 |
| SIG@2004-11-16 | SIG | 0.027% | 1.3% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -1.3% | 2517 |
| VNDA@2006-04-12 | VNDA | 0.024% | 1.2% | 2098 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.2% | 901 |
| TGI@2004-01-02 | TGI | 0.023% | 1.1% | 2517 |
| SA@2004-04-20 | SA | -0.022% | -1.1% | 2392 |
| EROS@2013-11-13 | EROS | -0.021% | -1.1% | 963 |
| SCHN@2004-01-02 | SCHN | -0.021% | -1.0% | 2517 |
| PCRX@2011-02-03 | PCRX | -0.021% | -1.0% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1347% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00041 | 281.1% | -0.1165% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1142% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00115 | -87.3% | -0.1006% | -0.5% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00068 | 145.0% | 0.0991% | 0.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00108 | -91.8% | -0.0988% | -0.5% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00080 | 119.6% | 0.0957% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00086 | 110.5% | 0.0952% | 0.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00131 | 69.6% | -0.0913% | -0.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00122 | -72.0% | -0.0880% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.14 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **66,565**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
