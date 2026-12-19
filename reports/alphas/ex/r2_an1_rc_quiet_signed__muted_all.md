# r2_an1_rc_quiet_signed__muted_all

As muted on every rating change (no quiet filter): does the filter still matter once the reaction is known?.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.81 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.06 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 23% / 34% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 3.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.81 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.71 | 0.67 |
| residual Sharpe after momentum and reversal | 0.81 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.89 |
| rank IC x 100 | 0.13 | 0.19 |
| IC t-stat | 3.09 | 4.38 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.52 |
| Sharpe, gross, best-net half-life | 0.97 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.99 | **0.81** | 0.03 | 0.12 | 0.05 |
| unsmoothed (h0) | 0.71 | 0.60 | 0.02 | 0.20 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.23 | 0.10 | 0.01 | 0.03 | 0.04 | 0.10 | -0.26 | -0.00 | -0.13 | -0.08 | 0.03 | -0.02 | 0.03 | 0.02 | 0.16 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.71 | -2.73% | 6.44% | 51.1% |
| 2 | -0.41 | 0.39 | -1.87% | 3.40% | 27.0% |
| 5 | -0.16 | 0.50 | -0.59% | 2.15% | 17.1% |
| 10 | 0.13 | 0.69 | 0.37% | 1.41% | 11.2% |
| 20 | 0.40 | 0.89 | 0.96% | 0.91% | 7.2% |
| 40 | 0.57 | 0.99 | 1.17% | 0.62% | 5.0% |
| 60 | 0.57 | 0.97 | 1.11% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.05 | 0.05 | 0.05 | 0.07 | 0.07 | 0.08 | 0.05 | 0.05 | 0.05 | 0.08 | 0.05 | 0.06 | 0.03 | 0.04 | 0.07 | 0.08 | 0.04 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.43 | 1.02 | 0.82 | -0.71 | 1.34 | 0.96 |
| 2013 | 0.12 | 1.00 | 0.39 | 1.35 | -0.25 | 0.90 | 0.35 |
| 2014 | 0.11 | 1.86 | 1.42 | -0.08 | -1.32 | 2.23 | 1.83 |
| 2015 | 0.15 | 0.91 | 0.44 | 1.93 | 0.65 | 0.61 | 0.17 |
| 2016 | 0.13 | -1.35 | -1.85 | 0.30 | -1.03 | -1.30 | -1.78 |
| 2017 | 0.05 | 1.69 | 1.21 | 1.44 | 0.21 | 1.56 | 1.11 |
| 2018 | 0.19 | 0.58 | 0.11 | 0.61 | -0.72 | 0.46 | 0.02 |
| 2019 | 0.01 | 0.88 | 0.44 | -0.24 | -1.45 | 1.08 | 0.65 |
| 2020 | 0.31 | -0.16 | -0.48 | 1.01 | 0.14 | -0.26 | -0.56 |
| 2021 | 0.13 | 3.26 | 2.91 | 0.24 | -0.70 | 3.30 | 2.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.99

- Top 1% of name-days: 36% of the gross P&L (23% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.13% against 2.04%).
- Against the market: long side 0.89% a year (Sharpe 0.43), short side 1.10% (Sharpe 0.56; positive = its names lagged the market); long share 45%. Raw: long 8.77%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.55% | 0.74 | 0.12 |
| mid | 43% | 0.87% | 0.77 | 0.29 |
| high | 30% | 0.62% | 0.40 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACHN@2006-10-26 | ACHN | 0.138% | 6.8% | 936 |
| APA@2004-01-02 | APA | -0.127% | -6.2% | 2496 |
| ESPR@2013-06-26 | ESPR | 0.119% | 5.8% | 1750 |
| TLRY@2018-07-19 | TLRY | 0.108% | 5.3% | 410 |
| SPWRA@2008-09-30 | SPWR | 0.089% | 4.4% | 2268 |
| RIG@2004-01-02 | RIG | 0.083% | 4.1% | 1929 |
| TDSC@2004-01-02 | DDD | 0.074% | 3.6% | 2216 |
| SRAQ@2016-04-15 | CDEV | 0.072% | 3.5% | 285 |
| WLL@2004-01-02 | WLL | 0.071% | 3.5% | 1971 |
| ZYME@2017-04-28 | ZYME | 0.070% | 3.5% | 569 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | APA@2004-01-02 | APA | 0.00911 | -53.9% | -0.4906% | -2.4% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01823 | 24.8% | 0.4520% | 2.2% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.01692 | -23.7% | -0.4002% | -2.0% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00792 | -46.1% | -0.3653% | -1.8% |  |
| 2014-08-25 | ACHN@2006-10-26 | ACHN | 0.03232 | 10.5% | 0.3378% | 1.7% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.01429 | -21.3% | -0.3050% | -1.5% |  |
| 2019-08-20 | TPNL@2018-08-10 | PAYS | 0.02794 | 10.8% | 0.3028% | 1.5% |  |
| 2014-08-26 | ACHN@2006-10-26 | ACHN | 0.03231 | 9.0% | 0.2908% | 1.4% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00604 | -46.9% | 0.2830% | 1.4% |  |
| 2020-03-16 | APA@2004-01-02 | APA | 0.00863 | -32.3% | -0.2790% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -11% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 4.61% against 3.95%).
- Against the market: long side 3.30% a year (Sharpe 0.72), short side 0.65% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 11.19%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.67% | 0.68 | 0.10 |
| mid | 31% | 1.23% | 0.37 | 0.27 |
| high | 27% | 1.05% | 0.25 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.448% | 11.3% | 296 |
| ITMN@2004-01-02 | ITMN | -0.374% | -9.4% | 49 |
| MGNX@2013-10-10 | MGNX | -0.311% | -7.9% | 63 |
| HP@2004-01-02 | HP | -0.302% | -7.6% | 478 |
| PTEN@2004-01-02 | PTEN | 0.290% | 7.3% | 341 |
| APA@2004-01-02 | APA | -0.265% | -6.7% | 351 |
| TSLA@2010-06-29 | TSLA | -0.258% | -6.5% | 354 |
| ECA@2004-01-02 | ECA | 0.255% | 6.5% | 276 |
| ACHN@2006-10-26 | ACHN | 0.248% | 6.3% | 56 |
| OAS@2010-06-17 | OAS | -0.247% | -6.2% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.09244 | 35.4% | -3.2731% | -8.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02383 | 130.4% | -3.1081% | -7.9% |  |
| 2017-09-07 | BCRX@2004-01-02 | BCRX | 0.10192 | 20.4% | 2.0754% | 5.3% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.04823 | 33.2% | 1.5993% | 4.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01736 | -87.3% | 1.5161% | 3.8% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01549 | 76.6% | -1.1867% | -3.0% |  |
| 2015-12-30 | WTW@2004-01-02 | WTW | 0.05948 | 19.0% | 1.1300% | 2.9% |  |
| 2020-03-11 | NBL@2004-01-02 | NBL | 0.05445 | -20.1% | -1.0937% | -2.8% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01991 | 54.5% | -1.0843% | -2.7% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | 0.03714 | 29.0% | 1.0752% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **87,369**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
