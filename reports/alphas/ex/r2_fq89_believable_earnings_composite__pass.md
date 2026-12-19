# r2_fq89_believable_earnings_composite__pass

Share of the six checks passed (component above its industry median), at least 3 computable: the thesis's 'passes all of them' read literally.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.00 |
| residual Sharpe after momentum and reversal | 0.44 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.13 |
| rank IC x 100 | 0.36 | 0.64 |
| IC t-stat | 4.13 | 4.22 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.00 |
| Sharpe, gross, best-net half-life | 0.29 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.44** | -0.07 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.32 | 0.44 | -0.07 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.39 | 0.01 | 0.04 | -0.24 | -0.20 | 0.17 | -0.19 | 0.12 | 0.26 | 0.08 | 0.45 | 0.17 | -0.27 | 0.37 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.32 | -0.15% | 0.44% | 3.5% |
| 2 | -0.10 | 0.26 | -0.16% | 0.35% | 2.8% |
| 5 | -0.10 | 0.25 | -0.16% | 0.32% | 2.5% |
| 10 | -0.11 | 0.22 | -0.18% | 0.30% | 2.4% |
| 20 | -0.10 | 0.22 | -0.16% | 0.28% | 2.2% |
| 40 | -0.05 | 0.27 | -0.08% | 0.27% | 2.1% |
| 60 | -0.03 | 0.29 | -0.05% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.07 | -0.64 | -0.07 | -0.64 | -0.14 | -0.56 |
| 2013 | 0.22 | -0.76 | -1.37 | -0.76 | -1.37 | -0.67 | -1.13 |
| 2014 | 0.54 | -0.03 | -0.59 | -0.03 | -0.59 | -0.63 | -1.05 |
| 2015 | 0.36 | 0.83 | 0.34 | 0.83 | 0.34 | 0.91 | 0.52 |
| 2016 | 0.42 | 1.48 | 1.02 | 1.48 | 1.02 | 1.43 | 1.07 |
| 2017 | 0.52 | 0.37 | -0.11 | 0.37 | -0.11 | -0.10 | -0.45 |
| 2018 | 0.52 | 1.11 | 0.65 | 1.11 | 0.65 | 0.84 | 0.49 |
| 2019 | -0.02 | -0.89 | -1.39 | -0.89 | -1.39 | -1.27 | -1.63 |
| 2020 | -0.42 | -1.44 | -1.74 | -1.44 | -1.74 | -0.90 | -1.14 |
| 2021 | 1.08 | 2.49 | 2.19 | 2.49 | 2.19 | 2.61 | 2.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -59% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.73% against 0.54%).
- Against the market: long side 0.41% a year (Sharpe 0.39), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 80%. Raw: long 8.29%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | 0.77% | 0.90 | 0.31 |
| mid | -6% | -0.03% | -0.04 | 0.33 |
| high | -36% | -0.19% | -0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.043% | 7.9% | 2307 |
| STRP@2013-08-01 |  | 0.042% | 7.8% | 565 |
| ALNY@2004-05-28 | ALNY | -0.041% | -7.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.040% | -7.5% | 2478 |
| DDS@2004-01-02 | DDS | 0.037% | 6.9% | 2517 |
| VC@2011-01-10 | VC | -0.037% | -6.8% | 2306 |
| AVII@2004-01-02 | SRPT | -0.036% | -6.7% | 2328 |
| ASF@2004-01-02 | NSP | 0.036% | 6.6% | 2517 |
| MANH@2004-01-02 | MANH | 0.034% | 6.3% | 2480 |
| CVNA@2017-04-28 | CVNA | -0.034% | -6.2% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00158 | 146.0% | 0.2304% | 4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00133 | 171.6% | -0.2286% | -4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1866% | -3.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00130 | 110.5% | -0.1437% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00082 | 172.2% | -0.1409% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1328% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1305% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1300% | 2.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00114 | 106.0% | -0.1203% | -2.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00161 | 62.4% | 0.1004% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.34 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **89,721**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
