# r2_an1_rc_quiet_signed__muted_nonews

As muted on rating changes without a NEWS / ERN article (moves ignored), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.79 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 25% / 30% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 1.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.86 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.14 |
| residual Sharpe after momentum and reversal | 0.58 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.94 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 2.44 | 3.13 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.46 |
| Sharpe, gross, best-net half-life | 0.73 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.54 |
| best-net half-life | 40 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.58** | 0.01 | 0.11 | 0.04 |
| unsmoothed (h0) | 0.17 | 0.06 | 0.11 | 0.20 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | 0.04 | -0.03 | 0.02 | 0.02 | 0.03 | -0.24 | -0.00 | -0.08 | -0.05 | 0.00 | 0.04 | 0.01 | 0.01 | 0.07 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.17 | -6.02% | 6.99% | 55.5% |
| 2 | -0.55 | 0.13 | -3.12% | 3.61% | 28.7% |
| 5 | -0.21 | 0.36 | -0.90% | 2.23% | 17.7% |
| 10 | 0.02 | 0.51 | 0.07% | 1.44% | 11.5% |
| 20 | 0.20 | 0.64 | 0.53% | 0.92% | 7.3% |
| 40 | 0.33 | 0.73 | 0.70% | 0.62% | 4.9% |
| 60 | 0.32 | 0.72 | 0.63% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.05 | -0.01 | 0.05 | 0.08 | 0.03 | 0.02 | 0.04 | 0.06 | 0.07 | 0.11 | 0.11 | 0.04 | 0.01 | -0.04 | -0.01 | -0.00 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.64 | 0.20 | 0.64 | -0.56 | 0.64 | 0.20 |
| 2013 | 0.26 | 1.51 | 0.97 | 1.60 | 0.06 | 1.51 | 0.97 |
| 2014 | -0.07 | 1.57 | 1.16 | -1.83 | -2.95 | 1.57 | 1.16 |
| 2015 | 0.16 | 0.54 | 0.14 | 1.56 | 0.49 | 0.54 | 0.14 |
| 2016 | -0.10 | -0.66 | -1.08 | -0.41 | -1.57 | -0.66 | -1.08 |
| 2017 | 0.18 | 1.94 | 1.51 | 1.46 | 0.30 | 1.94 | 1.51 |
| 2018 | 0.19 | 0.29 | -0.21 | 0.35 | -0.77 | 0.29 | -0.21 |
| 2019 | -0.06 | 1.13 | 0.70 | -0.49 | -1.49 | 1.13 | 0.70 |
| 2020 | 0.28 | -0.39 | -0.70 | -0.12 | -0.77 | -0.39 | -0.70 |
| 2021 | -0.01 | 1.79 | 1.41 | -0.38 | -1.39 | 1.79 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 18% of the gross P&L (25% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.66% against 1.57%).
- Against the market: long side 0.29% a year (Sharpe 0.12), short side 1.25% (Sharpe 0.50; positive = its names lagged the market); long share 19%. Raw: long 8.16%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.29% | 0.32 | 0.11 |
| mid | 62% | 0.98% | 0.70 | 0.30 |
| high | 19% | 0.31% | 0.18 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.141% | 9.0% | 1750 |
| WLL@2004-01-02 | WLL | 0.127% | 8.1% | 1971 |
| MRO@2004-01-02 | MRO | 0.116% | 7.4% | 2273 |
| RIG@2004-01-02 | RIG | 0.113% | 7.2% | 1929 |
| HP@2004-01-02 | HP | -0.111% | -7.1% | 2517 |
| HAL@2004-01-02 | HAL | -0.110% | -7.0% | 2297 |
| KEYW@2010-10-01 | KEYW | 0.097% | 6.2% | 462 |
| DVN@2004-01-02 | DVN | 0.096% | 6.1% | 2488 |
| ALB@2004-01-02 | ALB | -0.094% | -6.0% | 2009 |
| NFX@2004-01-02 |  | 0.088% | 5.6% | 1801 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01078 | 48.9% | -0.5274% | -3.4% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01936 | 24.8% | 0.4802% | 3.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00621 | 74.1% | 0.4603% | 2.9% |  |
| 2016-11-30 | ATW@2004-01-02 | ATW | -0.02109 | 21.0% | -0.4423% | -2.8% |  |
| 2021-07-13 | MFS@2016-03-04 | WBT | -0.06179 | -6.7% | 0.4116% | 2.6% |  |
| 2017-11-10 | TTD@2016-09-21 | TTD | -0.02685 | -14.0% | 0.3753% | 2.4% |  |
| 2021-12-03 | DASH@2020-12-09 | DASH | 0.07378 | -5.1% | -0.3735% | -2.4% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.00893 | 40.6% | -0.3629% | -2.3% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00754 | -46.9% | 0.3535% | 2.3% |  |
| 2021-12-16 | DASH@2020-12-09 | DASH | 0.04472 | -7.6% | -0.3377% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -268% of the gross P&L (13% of the absolute contributions); top 10 names: -129%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.72% against 1.21%).
- Against the market: long side 0.60% a year (Sharpe 0.10), short side 0.57% (Sharpe 0.10; positive = its names lagged the market); long share 51%. Raw: long 8.78%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.52% | 0.15 | 0.09 |
| mid | 59% | 0.71% | 0.15 | 0.29 |
| high | -2% | -0.02% | -0.00 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | -0.592% | -48.8% | 413 |
| PTEN@2004-01-02 | PTEN | 0.474% | 39.1% | 277 |
| SM@2004-01-02 | SM | -0.393% | -32.4% | 219 |
| ITMN@2004-01-02 | ITMN | -0.375% | -30.9% | 16 |
| MYGN@2004-01-02 | MYGN | -0.368% | -30.4% | 30 |
| EV@2004-01-02 | EV | 0.325% | 26.8% | 118 |
| MGNX@2013-10-10 | MGNX | -0.322% | -26.5% | 30 |
| OIS@2004-01-02 | OIS | -0.321% | -26.5% | 139 |
| ECA@2004-01-02 | ECA | 0.315% | 26.0% | 170 |
| CSTM@2013-05-23 | CSTM | -0.306% | -25.2% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.06613 | 54.5% | -3.6016% | -29.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02654 | 130.4% | -3.4610% | -28.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.09542 | 35.4% | -3.3788% | -27.9% |  |
| 2018-08-09 | ELF@2016-09-22 | ELF | 0.09033 | -33.9% | -3.0654% | -25.3% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.05833 | 48.1% | 2.8084% | 23.2% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.07785 | 33.2% | 2.5814% | 21.3% |  |
| 2020-11-09 | PAMT@2012-03-22 | HEAR | 0.13169 | -18.3% | -2.4106% | -19.9% |  |
| 2021-11-05 | VIR@2019-10-11 | VIR | 0.12491 | -14.8% | -1.8457% | -15.2% |  |
| 2017-03-01 | ESPR@2013-06-26 | ESPR | 0.10875 | 16.3% | 1.7745% | 14.6% |  |
| 2016-06-06 | UNT@2004-01-02 | UNT | -0.13786 | 12.3% | -1.6903% | -14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.20 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **88,195**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
