# r2_nw3_bad_news_drift_asymmetry__1530_vsall_flat

[1530] -1 on every hard-news event with |z1530| >= 1, against every other name at 0 (size and sign of the move ignored).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.83 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 19% / -27% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.76 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.46 | 0.40 |
| residual Sharpe after momentum and reversal | 0.81 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.70 |
| rank IC x 100 | 0.15 | -0.15 |
| IC t-stat | 1.06 | -1.23 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.32 |
| Sharpe, gross, best-net half-life | 0.67 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.81** | 0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.42 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.12 | 0.00 | 0.17 | -0.26 | -0.11 | 0.15 | -0.04 | 0.06 | -0.03 | -0.03 | 0.01 | 0.07 | 0.01 | -0.01 | 0.18 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 0.46 | -1.92% | 2.51% | 19.9% |
| 2 | -0.48 | 0.77 | -0.79% | 1.79% | 14.2% |
| 5 | -0.22 | 0.87 | -0.33% | 1.39% | 11.0% |
| 10 | -0.04 | 0.85 | -0.06% | 1.03% | 8.2% |
| 20 | 0.07 | 0.76 | 0.10% | 0.74% | 5.9% |
| 40 | 0.14 | 0.67 | 0.20% | 0.55% | 4.3% |
| 60 | 0.13 | 0.59 | 0.21% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.12 | 0.13 | 0.14 | 0.17 | 0.16 | 0.12 | 0.13 | 0.19 | 0.20 | 0.16 | 0.17 | 0.16 | 0.22 | 0.21 | 0.20 | 0.21 | 0.22 | 0.19 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.29 | -0.93 | 0.77 | -0.96 | -0.38 | -0.95 |
| 2013 | -0.33 | 0.12 | -1.25 | 0.98 | -0.84 | -1.95 | -2.61 |
| 2014 | 0.82 | 1.56 | 0.06 | 1.50 | -0.69 | 0.28 | -0.42 |
| 2015 | 0.62 | 1.51 | 0.31 | 0.70 | -0.88 | 1.34 | 0.74 |
| 2016 | -0.57 | 0.14 | -0.94 | 0.64 | -0.88 | 0.75 | 0.28 |
| 2017 | 0.73 | 1.23 | -0.09 | 0.82 | -1.00 | 2.38 | 1.75 |
| 2018 | 0.47 | 1.50 | 0.36 | 1.34 | -0.26 | 1.46 | 0.91 |
| 2019 | 0.13 | -0.40 | -1.43 | -2.47 | -3.89 | 0.78 | 0.24 |
| 2020 | 0.15 | 1.94 | 1.15 | 0.67 | -0.50 | 1.60 | 1.16 |
| 2021 | -0.62 | 0.76 | -0.13 | 0.55 | -0.67 | 0.05 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: -125% of the gross P&L (19% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.20% against 1.31%).
- Against the market: long side 0.04% a year (Sharpe 0.04), short side 1.24% (Sharpe 0.76; positive = its names lagged the market); long share 3%. Raw: long 7.91%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.24% | -0.29 | 0.22 |
| mid | 80% | 1.05% | 1.08 | 0.31 |
| high | 38% | 0.50% | 0.48 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.122% | -9.4% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.079% | 6.1% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.073% | -5.6% | 525 |
| CSIQ@2006-11-09 | CSIQ | -0.057% | -4.4% | 2142 |
| ITCI@2014-01-31 | ITCI | 0.053% | 4.1% | 1595 |
| OMER@2009-10-08 | OMER | -0.047% | -3.6% | 1742 |
| AERI@2013-10-25 | AERI | -0.046% | -3.5% | 1723 |
| AAPL@2004-01-02 | AAPL | -0.046% | -3.5% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.046% | -3.5% | 2181 |
| TGTX@2013-05-30 | TGTX | -0.044% | -3.3% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00377 | 103.9% | -0.3915% | -3.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00318 | 83.9% | -0.2665% | -2.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00277 | 87.0% | -0.2407% | -1.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00363 | -62.3% | 0.2263% | 1.7% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00509 | -42.8% | 0.2178% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00179 | 121.7% | -0.2178% | -1.7% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00382 | 54.5% | -0.2081% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2073% | 1.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00269 | 74.6% | -0.2004% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00200 | 95.2% | -0.1906% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -324% of the gross P&L (24% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.95% against 0.84%).
- Against the market: long side -0.14% a year (Sharpe -0.12), short side 0.96% (Sharpe 0.46; positive = its names lagged the market); long share -17%. Raw: long 7.73%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.35% | -0.35 | 0.22 |
| mid | 94% | 0.79% | 0.68 | 0.30 |
| high | 48% | 0.40% | 0.32 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.130% | -15.5% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.084% | 10.0% | 2517 |
| IMMU@2004-01-02 |  | -0.076% | -9.1% | 926 |
| NVAX@2004-01-02 | NVAX | -0.076% | -9.0% | 985 |
| PTCT@2013-06-20 | PTCT | 0.072% | 8.5% | 1826 |
| MRNA@2018-12-07 | MRNA | -0.066% | -7.9% | 525 |
| AAPL@2004-01-02 | AAPL | -0.066% | -7.8% | 2517 |
| CODX@2017-07-12 | CODX | 0.065% | 7.7% | 442 |
| RETA@2016-05-26 | RETA | -0.065% | -7.7% | 838 |
| CLF@2004-01-02 | CLF | -0.058% | -6.9% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00850 | 62.5% | -0.5316% | -6.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00480 | 103.9% | -0.4981% | -5.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00327 | 121.7% | -0.3984% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00291 | 134.8% | -0.3920% | -4.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00354 | 95.2% | -0.3371% | -4.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00266 | 124.5% | -0.3311% | -3.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00507 | -62.3% | 0.3161% | 3.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00370 | 83.9% | -0.3101% | -3.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00353 | 83.4% | -0.2941% | -3.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00508 | 57.0% | -0.2895% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.07 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **34,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
