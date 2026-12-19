# r2_an1_rc_quiet_signed__muted_all_h5

As muted_all, DECAY 5.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.72 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.95 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 24% / 25% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.87 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.87 |
| residual Sharpe after momentum and reversal | 0.72 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.09 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 3.04 | 4.21 |
| P&L t-stat, gross, unsmoothed | 2.55 | 3.00 |
| Sharpe, gross, best-net half-life | 0.89 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.49 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.89 | **0.72** | 0.03 | 0.12 | 0.05 |
| unsmoothed (h0) | 0.74 | 0.69 | -0.03 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.21 | 0.10 | -0.01 | 0.04 | 0.05 | 0.06 | -0.25 | -0.01 | -0.12 | -0.06 | 0.03 | -0.02 | 0.02 | 0.02 | 0.12 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.74 | -5.11% | 10.63% | 84.4% |
| 2 | -0.40 | 0.52 | -2.22% | 4.84% | 38.4% |
| 5 | -0.26 | 0.47 | -1.04% | 2.68% | 21.3% |
| 10 | 0.05 | 0.63 | 0.15% | 1.62% | 12.8% |
| 20 | 0.32 | 0.80 | 0.82% | 0.99% | 7.9% |
| 40 | 0.47 | 0.89 | 1.02% | 0.67% | 5.3% |
| 60 | 0.46 | 0.86 | 0.95% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.01 | 0.00 | 0.04 | 0.01 | 0.07 | 0.01 | 0.07 | 0.05 | 0.01 | -0.04 | -0.01 | 0.13 | 0.11 | 0.05 | 0.06 | 0.04 | 0.04 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.34 | 0.94 | 0.51 | -1.30 | 1.34 | 0.94 |
| 2013 | 0.19 | 0.55 | -0.04 | 1.04 | -0.88 | 0.55 | -0.04 |
| 2014 | 0.00 | 1.37 | 0.94 | -0.44 | -2.10 | 1.37 | 0.94 |
| 2015 | 0.32 | 0.27 | -0.23 | 2.27 | 0.78 | 0.27 | -0.23 |
| 2016 | 0.29 | -1.01 | -1.50 | 1.35 | -0.21 | -1.01 | -1.50 |
| 2017 | -0.08 | 1.67 | 1.22 | 1.09 | -0.41 | 1.67 | 1.22 |
| 2018 | 0.14 | 0.88 | 0.35 | 0.30 | -1.41 | 0.88 | 0.35 |
| 2019 | 0.16 | 0.81 | 0.37 | -0.03 | -1.16 | 0.81 | 0.37 |
| 2020 | 0.05 | -0.27 | -0.57 | 1.69 | 0.51 | -0.27 | -0.57 |
| 2021 | -0.02 | 3.53 | 3.17 | -0.07 | -1.01 | 3.53 | 3.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.89

- Top 1% of name-days: 9% of the gross P&L (24% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.04% against 1.94%).
- Against the market: long side 0.97% a year (Sharpe 0.43), short side 0.91% (Sharpe 0.42; positive = its names lagged the market); long share 52%. Raw: long 8.85%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.65% | 0.82 | 0.12 |
| mid | 42% | 0.81% | 0.65 | 0.29 |
| high | 25% | 0.48% | 0.30 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACHN@2006-10-26 | ACHN | 0.185% | 9.6% | 936 |
| APA@2004-01-02 | APA | -0.131% | -6.7% | 2496 |
| ESPR@2013-06-26 | ESPR | 0.120% | 6.2% | 1750 |
| MRO@2004-01-02 | MRO | 0.105% | 5.4% | 2273 |
| TLRY@2018-07-19 | TLRY | 0.101% | 5.2% | 410 |
| ZYME@2017-04-28 | ZYME | 0.090% | 4.6% | 569 |
| SPWRA@2008-09-30 | SPWR | 0.089% | 4.6% | 2268 |
| RIG@2004-01-02 | RIG | 0.086% | 4.4% | 1929 |
| AVII@2004-01-02 | SRPT | -0.082% | -4.2% | 2047 |
| KGC@2004-01-02 | KGC | -0.081% | -4.2% | 783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-10 | PTEN@2004-01-02 | PTEN | 0.07907 | 7.2% | 0.5708% | 2.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00898 | -53.9% | -0.4835% | -2.5% |  |
| 2021-12-13 | PTEN@2004-01-02 | PTEN | 0.06938 | -6.3% | -0.4365% | -2.3% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01666 | 24.8% | 0.4133% | 2.1% |  |
| 2021-12-08 | PTEN@2004-01-02 | PTEN | 0.07192 | 5.1% | 0.3659% | 1.9% |  |
| 2014-08-25 | ACHN@2006-10-26 | ACHN | 0.03381 | 10.5% | 0.3533% | 1.8% |  |
| 2021-12-21 | PTEN@2004-01-02 | PTEN | 0.02766 | 12.7% | 0.3502% | 1.8% |  |
| 2014-08-15 | ACHN@2006-10-26 | ACHN | 0.03540 | 9.6% | 0.3397% | 1.8% |  |
| 2021-02-05 | BEAM@2020-02-06 | BEAM | -0.02950 | 11.3% | -0.3348% | -1.7% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.01111 | 28.7% | -0.3188% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 4% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 6.52% against 5.75%).
- Against the market: long side 3.45% a year (Sharpe 0.58), short side 2.28% (Sharpe 0.35; positive = its names lagged the market); long share 60%. Raw: long 10.82%, short -5.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.82% | 0.20 | 0.09 |
| mid | 1% | 0.04% | 0.01 | 0.25 |
| high | 85% | 4.88% | 0.84 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.807% | -14.0% | 33 |
| ESPR@2013-06-26 | ESPR | 0.512% | 8.9% | 61 |
| JOYG@2004-01-02 | JOY | 0.455% | 7.9% | 91 |
| SPR@2006-11-21 | SPR | 0.443% | 7.7% | 94 |
| HP@2004-01-02 | HP | -0.419% | -7.3% | 226 |
| VNE@2018-07-02 | VNE | -0.364% | -6.3% | 28 |
| FSLY@2019-05-17 | FSLY | 0.363% | 6.3% | 31 |
| GME@2004-01-02 | GME | -0.329% | -5.7% | 11 |
| RRC@2004-01-02 | RRC | 0.329% | 5.7% | 246 |
| BOX@2015-01-23 | BOX | -0.307% | -5.3% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.05688 | 130.4% | -7.4178% | -12.9% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | -0.13169 | 28.5% | -3.7505% | -6.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.03183 | -87.3% | 2.7798% | 4.8% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02813 | 92.7% | -2.6077% | -4.5% |  |
| 2017-05-25 | GCO@2004-01-02 | GCO | 0.11409 | -22.8% | -2.5993% | -4.5% |  |
| 2015-12-23 | WLL@2004-01-02 | WLL | -0.11859 | 18.3% | -2.1742% | -3.8% |  |
| 2020-03-11 | NBL@2004-01-02 | NBL | 0.10770 | -20.1% | -2.1634% | -3.8% |  |
| 2021-02-11 | CGC@2018-05-24 | CGC | -0.09795 | -22.1% | 2.1629% | 3.8% |  |
| 2012-06-21 | EOG@2004-01-02 | EOG | 0.30320 | -7.0% | -2.1075% | -3.7% |  |
| 2017-03-01 | ESPR@2013-06-26 | ESPR | 0.12660 | 16.3% | 2.0656% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.03 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **88,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
