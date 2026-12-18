# r2_pr20_semibeta_spread__c_skip21

As __c with the semibetas through t-22 (latest 21 sessions out).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.18 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.17 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 13% / 34% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.13 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | 0.12 |
| residual Sharpe after momentum and reversal | 0.18 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.13 |
| rank IC x 100 | -0.05 | -0.09 |
| IC t-stat | -0.39 | -0.63 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.37 |
| Sharpe, gross, best-net half-life | 0.15 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.43 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.15 | **0.18** | -0.14 | 0.06 | 0.09 |
| unsmoothed (h0) | 0.13 | 0.10 | -0.12 | 0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.10 | 0.12 | 0.11 | -0.09 | 0.16 | -0.25 | -0.11 | 0.37 | -0.25 | -0.07 | -0.04 | -0.04 | -0.07 | 0.24 | 0.43 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.13 | -0.98% | 1.04% | 8.2% |
| 2 | -0.28 | 0.07 | -0.66% | 0.58% | 4.6% |
| 5 | -0.22 | 0.08 | -0.52% | 0.45% | 3.6% |
| 10 | -0.15 | 0.12 | -0.36% | 0.39% | 3.1% |
| 20 | -0.11 | 0.15 | -0.25% | 0.35% | 2.7% |
| 40 | -0.12 | 0.13 | -0.28% | 0.32% | 2.5% |
| 60 | -0.18 | 0.07 | -0.41% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.09 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.09 | -0.07 | -0.06 | -0.06 | -0.07 | -0.09 | -0.09 | -0.08 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.08 | -0.41 | -0.03 | -0.69 | -0.08 | -0.41 |
| 2013 | 0.17 | 0.54 | 0.12 | 0.37 | -0.59 | 0.54 | 0.12 |
| 2014 | -0.40 | 0.10 | -0.23 | -0.32 | -1.02 | 0.10 | -0.23 |
| 2015 | -0.75 | -0.35 | -0.61 | -0.49 | -1.09 | -0.35 | -0.61 |
| 2016 | -0.19 | -0.87 | -1.07 | -0.78 | -1.16 | -0.87 | -1.07 |
| 2017 | 0.65 | 1.21 | 0.85 | 1.05 | 0.25 | 1.21 | 0.85 |
| 2018 | -0.63 | -0.82 | -1.12 | -1.13 | -1.80 | -0.82 | -1.12 |
| 2019 | 0.43 | 1.77 | 1.38 | 1.83 | 1.05 | 1.77 | 1.38 |
| 2020 | 0.50 | 1.80 | 1.53 | 2.22 | 1.73 | 1.80 | 1.53 |
| 2021 | -0.17 | -0.44 | -0.61 | -0.47 | -0.80 | -0.44 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.15

- Top 1% of name-days: 113% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.39% against 0.34%).
- Against the market: long side 0.12% a year (Sharpe 0.09), short side 0.22% (Sharpe 0.16; positive = its names lagged the market); long share 36%. Raw: long 7.98%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | -0.28% | -0.25 | 0.36 |
| mid | 115% | 0.40% | 0.36 | 0.34 |
| high | 67% | 0.23% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.051% | 14.8% | 1695 |
| BOOT@2014-10-30 | BOOT | 0.042% | 12.3% | 1429 |
| MOXC@2016-11-15 | MOXC | 0.039% | 11.3% | 85 |
| SAGE@2014-07-18 | SAGE | 0.038% | 11.2% | 1502 |
| CLVS@2011-11-16 | CLVS | 0.036% | 10.5% | 1913 |
| AXSM@2015-11-19 | AXSM | -0.032% | -9.4% | 695 |
| NVAX@2004-01-02 | NVAX | -0.032% | -9.3% | 985 |
| SM@2004-01-02 | SM | 0.032% | 9.3% | 2307 |
| TGH@2007-10-10 | TGH | -0.030% | -8.6% | 2517 |
| MED@2004-01-02 | MED | -0.029% | -8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 230.9% | 0.3668% | 10.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00173 | 199.7% | -0.3448% | -10.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00158 | 140.1% | -0.2219% | -6.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00307 | 68.6% | -0.2108% | -6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00114 | 172.2% | -0.1965% | -5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1935% | 5.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00296 | 61.9% | -0.1829% | -5.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00120 | 145.0% | -0.1737% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1458% | 4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00145 | 98.0% | -0.1416% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 156% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.39% against 0.31%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 60%. Raw: long 8.04%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.14% | -0.12 | 0.36 |
| mid | 90% | 0.27% | 0.25 | 0.34 |
| high | 55% | 0.17% | 0.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.045% | 14.7% | 2307 |
| SAGE@2014-07-18 | SAGE | 0.037% | 12.3% | 1502 |
| MED@2004-01-02 | MED | -0.036% | -11.8% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.036% | 11.6% | 1429 |
| YELL@2004-01-02 | YRCW | 0.034% | 11.0% | 1386 |
| MOXC@2016-11-15 | MOXC | 0.034% | 11.0% | 85 |
| AMC@2013-12-18 | AMC | -0.033% | -11.0% | 1437 |
| AXSM@2015-11-19 | AXSM | -0.032% | -10.5% | 695 |
| HTI@2004-11-01 | HALO | 0.032% | 10.5% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.030% | -9.7% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2912% | -9.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00110 | 172.2% | -0.1889% | -6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00120 | 140.1% | -0.1680% | -5.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1670% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1623% | -5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1605% | 5.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00257 | 61.9% | -0.1590% | -5.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00217 | 68.6% | -0.1490% | -4.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00152 | 98.0% | -0.1488% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1484% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **6,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
