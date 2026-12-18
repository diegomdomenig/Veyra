# r2_nw3_bad_news_drift_asymmetry__1530_vsall

[1530] as __1530, against every other name at 0 (ungated).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.79 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -133% / 20% / -17% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.79 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.53 | 0.49 |
| residual Sharpe after momentum and reversal | 0.81 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.74 |
| rank IC x 100 | 0.08 | -0.08 |
| IC t-stat | 0.54 | -0.65 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.63 |
| Sharpe, gross, best-net half-life | 0.67 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.22 |
| best-net half-life | 60 | 40 |
| style R² | 0.20 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.83 | **0.81** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.54 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.01 | 0.18 | -0.27 | -0.12 | 0.18 | 0.00 | 0.06 | -0.04 | -0.05 | -0.00 | 0.06 | -0.00 | -0.00 | 0.20 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.53 | -1.89% | 2.71% | 21.5% |
| 2 | -0.42 | 0.76 | -0.76% | 1.86% | 14.7% |
| 5 | -0.19 | 0.83 | -0.31% | 1.42% | 11.3% |
| 10 | -0.02 | 0.82 | -0.03% | 1.05% | 8.3% |
| 20 | 0.11 | 0.77 | 0.17% | 0.75% | 5.9% |
| 40 | 0.21 | 0.72 | 0.32% | 0.55% | 4.4% |
| 60 | 0.21 | 0.67 | 0.34% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.04 | 0.04 | 0.04 | 0.04 | 0.02 | -0.01 | 0.01 | 0.06 | 0.08 | 0.04 | 0.09 | 0.07 | 0.14 | 0.12 | 0.12 | 0.15 | 0.15 | 0.14 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.45 | -0.69 | 0.50 | -1.12 | -0.11 | -0.59 |
| 2013 | -0.40 | 0.25 | -1.06 | 1.41 | -0.41 | -2.09 | -2.67 |
| 2014 | 0.70 | 1.40 | 0.00 | 1.45 | -0.62 | 0.52 | -0.06 |
| 2015 | 0.62 | 1.17 | 0.06 | 0.79 | -0.71 | 0.96 | 0.43 |
| 2016 | -0.69 | -0.15 | -1.16 | 0.52 | -0.96 | 0.70 | 0.28 |
| 2017 | 0.65 | 1.14 | -0.09 | 0.87 | -0.83 | 2.50 | 1.99 |
| 2018 | 0.52 | 1.06 | -0.04 | 1.35 | -0.22 | 1.34 | 0.87 |
| 2019 | 0.07 | -0.37 | -1.33 | -2.58 | -3.96 | 0.28 | -0.19 |
| 2020 | 0.22 | 2.23 | 1.49 | 1.01 | -0.13 | 1.72 | 1.34 |
| 2021 | -0.87 | 0.86 | 0.03 | 0.71 | -0.48 | 0.25 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.83

- Top 1% of name-days: -133% of the gross P&L (20% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.23% against 1.36%).
- Against the market: long side -0.04% a year (Sharpe -0.03), short side 1.38% (Sharpe 0.77; positive = its names lagged the market); long share -3%. Raw: long 7.83%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.13% | -0.14 | 0.23 |
| mid | 74% | 1.01% | 0.98 | 0.31 |
| high | 35% | 0.47% | 0.43 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.118% | -8.6% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.097% | 7.1% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.079% | -5.8% | 525 |
| ITCI@2014-01-31 | ITCI | 0.058% | 4.3% | 1595 |
| CSIQ@2006-11-09 | CSIQ | -0.057% | -4.2% | 2142 |
| ARWR@2004-09-03 | ARWR | 0.054% | 4.0% | 1429 |
| OMER@2009-10-08 | OMER | -0.052% | -3.8% | 1742 |
| TGTX@2013-05-30 | TGTX | -0.048% | -3.6% | 1579 |
| ALNY@2004-05-28 | ALNY | -0.047% | -3.4% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.045% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00384 | 83.9% | -0.3219% | -2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00361 | 87.0% | -0.3144% | -2.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00489 | -62.3% | 0.3047% | 2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00281 | 103.9% | -0.2917% | -2.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00384 | 74.6% | -0.2868% | -2.1% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00617 | -42.8% | 0.2637% | 1.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00592 | -44.4% | 0.2631% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00218 | 103.9% | -0.2262% | -1.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00354 | -59.5% | 0.2106% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2090% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -252% of the gross P&L (26% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.19% against 1.07%).
- Against the market: long side -0.18% a year (Sharpe -0.15), short side 1.24% (Sharpe 0.53; positive = its names lagged the market); long share -17%. Raw: long 7.69%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.23 |
| mid | 63% | 0.68% | 0.53 | 0.31 |
| high | 39% | 0.42% | 0.31 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.142% | -13.2% | 2517 |
| IMMU@2004-01-02 |  | -0.098% | -9.2% | 926 |
| NKTR@2004-01-02 | NKTR | 0.096% | 8.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.092% | -8.6% | 985 |
| RETA@2016-05-26 | RETA | -0.084% | -7.9% | 838 |
| AAPL@2004-01-02 | AAPL | -0.075% | -7.0% | 2517 |
| CODX@2017-07-12 | CODX | 0.070% | 6.5% | 442 |
| PTCT@2013-06-20 | PTCT | 0.067% | 6.3% | 1826 |
| MRNA@2018-12-07 | MRNA | -0.061% | -5.7% | 525 |
| CSIQ@2006-11-09 | CSIQ | -0.060% | -5.6% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00930 | 62.5% | -0.5815% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00384 | 134.8% | -0.5177% | -4.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00394 | 124.5% | -0.4903% | -4.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00648 | -62.3% | 0.4036% | 3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00458 | 87.0% | -0.3981% | -3.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00694 | 57.0% | -0.3956% | -3.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00373 | 103.9% | -0.3874% | -3.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00458 | 83.9% | -0.3842% | -3.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00483 | 77.5% | -0.3745% | -3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00370 | 99.8% | -0.3692% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **33,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
