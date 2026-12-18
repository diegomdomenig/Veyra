# r2_nw3_bad_news_drift_asymmetry__vsall

Main score traded against the market: ungated, every other universe name scores 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.67 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.64 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 20% / -18% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.54 |
| residual Sharpe after momentum and reversal | 0.67 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.64 |
| rank IC x 100 | 0.06 | -0.04 |
| IC t-stat | 0.44 | -0.28 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.78 |
| Sharpe, gross, best-net half-life | 0.52 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.13 |
| best-net half-life | 60 | 40 |
| style R² | 0.19 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.71 | **0.67** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.49 | 0.49 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.01 | 0.20 | -0.27 | -0.11 | 0.18 | -0.02 | 0.07 | -0.05 | -0.05 | -0.00 | 0.06 | 0.00 | 0.01 | 0.19 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.49 | -1.98% | 2.65% | 21.0% |
| 2 | -0.54 | 0.68 | -0.93% | 1.85% | 14.7% |
| 5 | -0.33 | 0.71 | -0.53% | 1.42% | 11.3% |
| 10 | -0.16 | 0.69 | -0.25% | 1.05% | 8.4% |
| 20 | -0.03 | 0.64 | -0.04% | 0.75% | 6.0% |
| 40 | 0.07 | 0.59 | 0.10% | 0.56% | 4.4% |
| 60 | 0.07 | 0.52 | 0.11% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.05 | 0.03 | 0.00 | -0.04 | -0.04 | 0.02 | 0.04 | 0.00 | 0.04 | 0.06 | 0.14 | 0.14 | 0.16 | 0.17 | 0.18 | 0.18 | 0.14 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.45 | -0.72 | -0.08 | -1.81 | -0.34 | -0.82 |
| 2013 | -0.31 | 0.40 | -1.00 | 1.27 | -0.83 | -2.06 | -2.64 |
| 2014 | 0.68 | 1.01 | -0.38 | 0.96 | -1.24 | 0.47 | -0.13 |
| 2015 | 0.42 | 1.09 | -0.06 | 0.63 | -1.06 | 0.46 | -0.07 |
| 2016 | -0.86 | -0.41 | -1.41 | -0.02 | -1.50 | 0.56 | 0.15 |
| 2017 | 0.59 | 0.83 | -0.35 | 0.47 | -1.22 | 2.20 | 1.71 |
| 2018 | 0.47 | 0.68 | -0.44 | 1.13 | -0.42 | 1.58 | 1.10 |
| 2019 | 0.12 | 0.03 | -0.95 | -1.62 | -2.99 | 0.44 | -0.06 |
| 2020 | 0.17 | 1.98 | 1.22 | 1.16 | -0.03 | 1.40 | 1.01 |
| 2021 | -0.84 | 0.74 | -0.13 | 1.29 | 0.02 | -0.03 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.71

- Top 1% of name-days: -152% of the gross P&L (20% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.98% against 1.14%).
- Against the market: long side -0.06% a year (Sharpe -0.06), short side 1.18% (Sharpe 0.69; positive = its names lagged the market); long share -6%. Raw: long 7.81%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.50% | -0.56 | 0.23 |
| mid | 96% | 1.10% | 1.07 | 0.31 |
| high | 48% | 0.55% | 0.52 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.087% | 7.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.082% | -7.2% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.078% | -6.9% | 525 |
| ITCI@2014-01-31 | ITCI | 0.059% | 5.2% | 1595 |
| ALNY@2004-05-28 | ALNY | -0.054% | -4.7% | 2517 |
| RIMM@2004-01-02 | BB | 0.052% | 4.6% | 2307 |
| TGTX@2013-05-30 | TGTX | -0.050% | -4.4% | 1579 |
| OMER@2009-10-08 | OMER | -0.047% | -4.1% | 1742 |
| OSTK@2004-01-02 | OSTK | -0.047% | -4.1% | 2181 |
| AAPL@2004-01-02 | AAPL | -0.046% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00352 | 83.9% | -0.2949% | -2.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00442 | -62.3% | 0.2754% | 2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00310 | 87.0% | -0.2696% | -2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00254 | 103.9% | -0.2640% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00248 | 103.9% | -0.2582% | -2.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00570 | -44.4% | 0.2533% | 2.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00333 | 74.6% | -0.2481% | -2.2% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00578 | -42.8% | 0.2472% | 2.2% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.00541 | 39.2% | -0.2119% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2066% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -301% of the gross P&L (25% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.88% against 0.91%).
- Against the market: long side -0.24% a year (Sharpe -0.19), short side 1.14% (Sharpe 0.53; positive = its names lagged the market); long share -27%. Raw: long 7.63%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.21% | -0.19 | 0.23 |
| mid | 91% | 0.83% | 0.69 | 0.30 |
| high | 32% | 0.29% | 0.24 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.115% | 12.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.090% | -9.9% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.078% | 8.6% | 1826 |
| ITCI@2014-01-31 | ITCI | 0.078% | 8.6% | 1595 |
| AAPL@2004-01-02 | AAPL | -0.070% | -7.7% | 2517 |
| CCXI@2012-02-08 | CCXI | 0.070% | 7.6% | 483 |
| VRX@2004-01-02 | BHC | 0.069% | 7.6% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.068% | -7.5% | 525 |
| ALNY@2004-05-28 | ALNY | -0.057% | -6.2% | 2517 |
| PCG@2004-01-02 | PCG | 0.056% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00392 | 124.5% | -0.4876% | -5.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00695 | 57.0% | -0.3959% | -4.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00634 | -62.3% | 0.3950% | 4.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00490 | 77.5% | -0.3797% | -4.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00430 | 87.0% | -0.3739% | -4.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00434 | 83.9% | -0.3645% | -4.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00566 | -61.9% | 0.3505% | 3.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00457 | 73.9% | -0.3373% | -3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00428 | 74.6% | -0.3192% | -3.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00532 | -59.5% | 0.3166% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **33,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
