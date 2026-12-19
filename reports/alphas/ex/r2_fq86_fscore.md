# r2_fq86_fscore

Piotroski F-score: nine yes/no checks (positive NI and CFO, rising ROA, CFO > NI, falling leverage, rising current ratio, no equity issued, rising gross margin, rising asset turnover), changes against 4 quarters earlier; missing check 0.5, at least 6 computable; ex-financials (variant a).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -930% / 11% / -116% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 6.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 6.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.04 |
| residual Sharpe after momentum and reversal | -0.01 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.11 |
| rank IC x 100 | 0.53 | 0.72 |
| IC t-stat | 6.32 | 5.73 |
| P&L t-stat, gross, unsmoothed | 0.36 | -0.12 |
| Sharpe, gross, best-net half-life | 0.12 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.45 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **-0.01** | 0.12 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.12 | -0.01 | 0.12 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | -0.32 | 0.03 | 0.04 | -0.25 | 0.24 | -0.03 | 0.01 | 0.26 | 0.02 | 0.03 | 0.44 | 0.09 | 0.05 | 0.45 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.12 | -0.51% | 0.47% | 3.7% |
| 2 | -0.33 | 0.04 | -0.57% | 0.39% | 3.1% |
| 5 | -0.36 | -0.00 | -0.62% | 0.36% | 2.9% |
| 10 | -0.39 | -0.04 | -0.66% | 0.34% | 2.7% |
| 20 | -0.41 | -0.07 | -0.69% | 0.32% | 2.6% |
| 40 | -0.34 | -0.02 | -0.58% | 0.30% | 2.4% |
| 60 | -0.32 | 0.00 | -0.54% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.47 | 0.45 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -0.57 | -1.24 | -0.57 | -1.24 | -0.57 | -1.24 |
| 2013 | 0.32 | -0.71 | -1.34 | -0.71 | -1.34 | -0.71 | -1.34 |
| 2014 | 0.85 | 0.91 | 0.41 | 0.91 | 0.41 | 0.91 | 0.41 |
| 2015 | 0.78 | 0.88 | 0.43 | 0.88 | 0.43 | 0.88 | 0.43 |
| 2016 | 0.56 | 0.16 | -0.29 | 0.16 | -0.29 | 0.16 | -0.29 |
| 2017 | 0.77 | 0.24 | -0.24 | 0.24 | -0.24 | 0.24 | -0.24 |
| 2018 | 0.44 | 0.01 | -0.47 | 0.01 | -0.47 | 0.01 | -0.47 |
| 2019 | -0.10 | -1.56 | -2.06 | -1.56 | -2.06 | -1.56 | -2.06 |
| 2020 | -0.04 | -1.27 | -1.56 | -1.27 | -1.56 | -1.27 | -1.56 |
| 2021 | 1.31 | 2.33 | 2.05 | 2.33 | 2.05 | 2.33 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -930% of the gross P&L (11% of the absolute contributions); top 10 names: -116%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.49% against 0.21%).
- Against the market: long side 0.29% a year (Sharpe 0.23), short side -0.11% (Sharpe -0.08; positive = its names lagged the market); long share 158%. Raw: long 8.17%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 152% | 0.32% | 0.34 | 0.31 |
| mid | 73% | 0.15% | 0.17 | 0.33 |
| high | -125% | -0.26% | -0.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.052% | -25.2% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.050% | -24.1% | 2517 |
| LE@2014-04-07 | LE | 0.042% | 20.3% | 1689 |
| NFLX@2004-01-02 | NFLX | -0.039% | -18.6% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.037% | -18.0% | 2392 |
| RUN@2015-08-05 | RUN | -0.035% | -17.0% | 1300 |
| STRP@2013-08-01 |  | -0.034% | -16.4% | 565 |
| REGN@2004-01-02 | REGN | -0.034% | -16.2% | 2517 |
| PI@2016-07-21 | PI | -0.033% | -16.0% | 1103 |
| FLGT@2016-09-29 | FLGT | 0.032% | 15.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1995% | -9.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1984% | -9.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1897% | -9.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1628% | -7.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1544% | -7.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00154 | -92.8% | 0.1426% | 6.9% | yes |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00283 | -48.6% | -0.1375% | -6.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00139 | 91.1% | 0.1266% | 6.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00153 | 81.1% | -0.1236% | -5.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00183 | 66.2% | 0.1209% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.62 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **82,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
