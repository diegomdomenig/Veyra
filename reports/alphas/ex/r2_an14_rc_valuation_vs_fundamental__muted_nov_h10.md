# r2_an14_rc_valuation_vs_fundamental__muted_nov_h10

As muted_nov, DECAY 10.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.83 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.09 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 23% / 34% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.84 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.82 |
| residual Sharpe after momentum and reversal | 0.83 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.93 |
| rank IC x 100 | 0.14 | 0.19 |
| IC t-stat | 3.43 | 4.45 |
| P&L t-stat, gross, unsmoothed | 3.12 | 3.05 |
| Sharpe, gross, best-net half-life | 1.01 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.02 | **0.83** | 0.07 | 0.12 | 0.07 |
| unsmoothed (h0) | 0.86 | 0.76 | 0.05 | 0.19 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.20 | 0.13 | 0.01 | 0.02 | 0.05 | 0.18 | -0.25 | 0.04 | -0.10 | -0.14 | -0.00 | -0.06 | 0.00 | 0.06 | 0.16 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.86 | -1.81% | 6.51% | 51.6% |
| 2 | -0.23 | 0.58 | -1.04% | 3.42% | 27.2% |
| 5 | -0.04 | 0.63 | -0.13% | 2.16% | 17.2% |
| 10 | 0.22 | 0.78 | 0.65% | 1.41% | 11.2% |
| 20 | 0.47 | 0.95 | 1.12% | 0.91% | 7.2% |
| 40 | 0.60 | 1.02 | 1.24% | 0.62% | 4.9% |
| 60 | 0.62 | 1.01 | 1.21% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.07 | 0.05 | 0.08 | 0.09 | 0.05 | 0.08 | 0.05 | 0.06 | 0.09 | 0.09 | 0.06 | 0.06 | 0.04 | 0.03 | 0.07 | 0.09 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.38 | 0.97 | 1.12 | -0.40 | 1.28 | 0.90 |
| 2013 | 0.15 | 1.54 | 0.94 | 1.61 | 0.03 | 1.47 | 0.91 |
| 2014 | 0.12 | 1.65 | 1.23 | 0.19 | -1.00 | 2.03 | 1.64 |
| 2015 | 0.17 | 1.06 | 0.58 | 2.48 | 1.28 | 0.73 | 0.28 |
| 2016 | 0.10 | -1.30 | -1.78 | 0.27 | -1.05 | -1.26 | -1.72 |
| 2017 | 0.07 | 1.56 | 1.08 | 1.63 | 0.42 | 1.45 | 1.01 |
| 2018 | 0.23 | 0.63 | 0.13 | 0.46 | -0.77 | 0.52 | 0.04 |
| 2019 | 0.03 | 0.79 | 0.32 | -0.28 | -1.49 | 1.14 | 0.69 |
| 2020 | 0.36 | 0.35 | 0.03 | 1.40 | 0.51 | 0.19 | -0.10 |
| 2021 | 0.03 | 2.79 | 2.44 | 0.06 | -0.87 | 2.89 | 2.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.02

- Top 1% of name-days: 23% of the gross P&L (23% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.21% against 2.11%).
- Against the market: long side 0.91% a year (Sharpe 0.44), short side 1.16% (Sharpe 0.58; positive = its names lagged the market); long share 44%. Raw: long 8.79%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.66% | 0.90 | 0.12 |
| mid | 34% | 0.72% | 0.61 | 0.29 |
| high | 34% | 0.73% | 0.46 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACHN@2006-10-26 | ACHN | 0.138% | 6.5% | 936 |
| APA@2004-01-02 | APA | -0.132% | -6.2% | 2496 |
| ESPR@2013-06-26 | ESPR | 0.112% | 5.3% | 1750 |
| SPWRA@2008-09-30 | SPWR | 0.109% | 5.2% | 2268 |
| TLRY@2018-07-19 | TLRY | 0.102% | 4.9% | 301 |
| TDSC@2004-01-02 | DDD | 0.089% | 4.2% | 2195 |
| RIG@2004-01-02 | RIG | 0.077% | 3.7% | 1929 |
| ZYME@2017-04-28 | ZYME | 0.075% | 3.5% | 569 |
| KEYW@2010-10-01 | KEYW | 0.072% | 3.4% | 462 |
| FTI@2004-01-02 | FTI | 0.069% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | APA@2004-01-02 | APA | 0.00910 | -53.9% | -0.4902% | -2.3% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01886 | 24.8% | 0.4677% | 2.2% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00834 | -46.1% | -0.3849% | -1.8% |  |
| 2021-07-13 | MFS@2016-03-04 | WBT | -0.05609 | -6.7% | 0.3737% | 1.8% |  |
| 2014-08-25 | ACHN@2006-10-26 | ACHN | 0.03255 | 10.5% | 0.3402% | 1.6% |  |
| 2021-07-06 | MFS@2016-03-04 | WBT | -0.04077 | 7.9% | -0.3236% | -1.5% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.01473 | -21.3% | -0.3144% | -1.5% |  |
| 2019-08-20 | TPNL@2018-08-10 | PAYS | 0.02854 | 10.8% | 0.3094% | 1.5% |  |
| 2014-08-26 | ACHN@2006-10-26 | ACHN | 0.03275 | 9.0% | 0.2947% | 1.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00396 | 74.1% | 0.2938% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -12% of the gross P&L (13% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 5.59% against 4.95%).
- Against the market: long side 4.20% a year (Sharpe 0.89), short side 0.76% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 12.08%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.69% | 0.65 | 0.10 |
| mid | 29% | 1.41% | 0.41 | 0.27 |
| high | 37% | 1.84% | 0.42 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.466% | 9.4% | 268 |
| ITMN@2004-01-02 | ITMN | -0.372% | -7.5% | 45 |
| MGNX@2013-10-10 | MGNX | -0.321% | -6.5% | 43 |
| PTEN@2004-01-02 | PTEN | 0.303% | 6.1% | 341 |
| HP@2004-01-02 | HP | -0.297% | -6.0% | 421 |
| KBH@2004-01-02 | KBH | -0.280% | -5.7% | 229 |
| ECA@2004-01-02 | ECA | 0.261% | 5.3% | 276 |
| SM@2004-01-02 | SM | -0.258% | -5.2% | 261 |
| APA@2004-01-02 | APA | -0.253% | -5.1% | 319 |
| OAS@2010-06-17 | OAS | -0.246% | -5.0% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.09370 | 35.4% | -3.3178% | -6.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02350 | 130.4% | -3.0654% | -6.2% |  |
| 2017-09-07 | BCRX@2004-01-02 | BCRX | 0.10192 | 20.4% | 2.0754% | 4.2% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.05429 | 33.2% | 1.8002% | 3.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01982 | -87.3% | 1.7307% | 3.5% | yes |
| 2018-09-05 | DLTH@2015-11-20 | DLTH | -0.11281 | 13.3% | -1.5022% | -3.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01665 | 76.6% | -1.2751% | -2.6% |  |
| 2015-12-30 | WTW@2004-01-02 | WTW | 0.06378 | 19.0% | 1.2117% | 2.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.02109 | 54.5% | -1.1488% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01234 | 92.7% | -1.1437% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.25 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **90,169**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
