# r2_pm10_jump_mom__firm

Drop jumps on days the industry itself moved >2 sd.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 15% / 45% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 37% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | 0.02 |
| residual Sharpe after momentum and reversal | 0.15 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.27 |
| rank IC x 100 | -0.03 | 0.01 |
| IC t-stat | -0.36 | 0.07 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.05 |
| Sharpe, gross, best-net half-life | 0.35 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.15** | 0.40 | -0.03 | 0.61 |
| unsmoothed (h0) | 0.03 | 0.06 | 0.21 | -0.14 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.20 | -0.00 | -0.02 | 0.05 | 0.75 | 0.03 | 0.23 | 0.17 | -0.25 | -0.30 | -0.31 | -0.16 | 0.19 | 0.63 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.03 | -1.14% | 0.95% | 7.5% |
| 2 | -0.49 | -0.00 | -0.96% | 0.70% | 5.6% |
| 5 | -0.41 | 0.02 | -0.82% | 0.61% | 4.8% |
| 10 | -0.30 | 0.09 | -0.60% | 0.54% | 4.3% |
| 20 | -0.15 | 0.19 | -0.31% | 0.47% | 3.7% |
| 40 | 0.02 | 0.31 | 0.04% | 0.41% | 3.2% |
| 60 | 0.08 | 0.35 | 0.18% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.04 | -0.01 | -0.03 | -0.02 | -0.01 | -0.01 | -0.02 | -0.03 | -0.04 | -0.03 | -0.02 | -0.00 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.34 | 0.06 | -0.30 | -0.95 | 0.34 | 0.06 |
| 2013 | 0.26 | 1.65 | 1.29 | 1.36 | 0.55 | 1.65 | 1.29 |
| 2014 | 0.04 | 0.48 | 0.15 | 0.71 | 0.08 | 0.48 | 0.15 |
| 2015 | 0.19 | 0.05 | -0.18 | 0.44 | -0.17 | 0.05 | -0.18 |
| 2016 | -0.35 | -1.71 | -2.04 | -0.93 | -1.66 | -1.71 | -2.04 |
| 2017 | 0.06 | 1.09 | 0.83 | 1.04 | 0.31 | 1.09 | 0.83 |
| 2018 | -0.02 | 0.72 | 0.44 | -0.04 | -0.74 | 0.72 | 0.44 |
| 2019 | -0.51 | -0.66 | -0.95 | -0.95 | -1.65 | -0.66 | -0.95 |
| 2020 | -0.05 | 0.03 | -0.20 | -0.48 | -0.91 | 0.03 | -0.20 |
| 2021 | 0.17 | 1.63 | 1.37 | 0.14 | -0.43 | 1.63 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 28% of the gross P&L (15% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.55% against 0.81%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side 0.29% (Sharpe 0.24; positive = its names lagged the market); long share 66%. Raw: long 8.36%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.03 | 0.34 |
| mid | 52% | 0.42% | 0.36 | 0.34 |
| high | 44% | 0.35% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.113% | 14.1% | 2285 |
| INHX@2004-06-04 |  | 0.059% | 7.3% | 40 |
| PRTA@2012-12-21 | PRTA | 0.058% | 7.2% | 1932 |
| OMI@2004-01-02 | OMI | 0.048% | 6.0% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.046% | -5.8% | 1972 |
| MSTR@2004-01-02 | MSTR | 0.046% | 5.7% | 2517 |
| MARA@2014-07-28 | MARA | 0.044% | 5.5% | 251 |
| MAXR@2017-10-10 | MAXR | 0.042% | 5.2% | 756 |
| PRPL@2018-02-05 | PRPL | -0.040% | -5.0% | 442 |
| AVII@2004-01-02 | SRPT | 0.040% | 5.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00349 | 199.7% | 0.6966% | 8.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00398 | 140.1% | 0.5570% | 6.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00376 | 85.8% | 0.3226% | 4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2469% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2382% | -3.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00384 | 61.9% | 0.2376% | 2.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00230 | 86.9% | 0.2002% | 2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00191 | 103.9% | 0.1982% | 2.5% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00312 | 61.9% | 0.1932% | 2.4% |  |
| 2020-04-08 | EFC@2010-10-08 | EFC | -0.00258 | 74.7% | -0.1929% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -32% of the gross P&L (15% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.14% against 0.06%).
- Against the market: long side 0.22% a year (Sharpe 0.18), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 314%. Raw: long 8.05%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 0.09% | 0.10 | 0.33 |
| mid | 71% | 0.04% | 0.05 | 0.34 |
| high | -109% | -0.07% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.067% | 105.9% | 2285 |
| APA@2004-01-02 | APA | -0.043% | -68.9% | 2496 |
| IRTC@2016-10-20 | IRTC | 0.043% | 67.6% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.040% | -64.1% | 442 |
| INHX@2004-06-04 |  | 0.038% | 60.8% | 40 |
| VSTO@2015-02-10 | VSTO | -0.036% | -56.6% | 1491 |
| SYNA@2004-01-02 | SYNA | 0.034% | 54.3% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.032% | 51.1% | 2517 |
| TGI@2004-01-02 | TGI | -0.031% | -48.8% | 2517 |
| NLNK@2011-11-11 | NLNK | -0.029% | -45.6% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00196 | 199.7% | 0.3910% | 62.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00259 | 140.1% | 0.3636% | 57.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2639% | -42.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00135 | 170.8% | -0.2302% | -36.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00250 | 85.8% | 0.2146% | 34.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00219 | -92.8% | 0.2033% | 32.4% | yes |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00088 | 229.0% | 0.2008% | 32.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00178 | 103.9% | 0.1846% | 29.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1638% | 26.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1606% | 25.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
