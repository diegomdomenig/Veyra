# r2_an78_sr_defended_drop__z25

As main with the shock threshold z[d] <= -2.5.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 22% / 150% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.30 |
| residual Sharpe after momentum and reversal | -0.09 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.02 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.20 | 0.79 |
| P&L t-stat, gross, unsmoothed | -1.06 | -0.90 |
| Sharpe, gross, best-net half-life | 0.10 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.09** | 0.29 | -0.02 | 0.29 |
| unsmoothed (h0) | -0.33 | -0.37 | 0.24 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.23 | -0.01 | 0.02 | 0.03 | 0.51 | 0.01 | 0.25 | 0.04 | -0.29 | -0.27 | -0.30 | -0.28 | 0.20 | 0.34 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.33 | -5.99% | 3.78% | 30.0% |
| 2 | -0.61 | -0.14 | -3.32% | 2.28% | 18.1% |
| 5 | -0.49 | -0.10 | -2.33% | 1.59% | 12.6% |
| 10 | -0.53 | -0.17 | -1.98% | 1.09% | 8.6% |
| 20 | -0.43 | -0.10 | -1.29% | 0.74% | 5.9% |
| 40 | -0.26 | 0.03 | -0.68% | 0.52% | 4.1% |
| 60 | -0.18 | 0.10 | -0.43% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.01 | 0.05 | 0.05 | 0.02 | -0.00 | -0.00 | 0.02 | 0.02 | -0.01 | 0.03 | 0.01 | 0.02 | -0.04 | -0.05 | -0.02 | 0.02 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.88 | -1.21 | 0.40 | -0.38 | -0.88 | -1.21 |
| 2013 | -0.11 | 0.72 | 0.38 | 0.11 | -0.83 | 0.72 | 0.38 |
| 2014 | 0.15 | 1.87 | 1.53 | 0.58 | 0.12 | 1.87 | 1.53 |
| 2015 | -0.07 | -0.26 | -0.55 | -1.98 | -2.64 | -0.26 | -0.55 |
| 2016 | -0.12 | -0.72 | -1.06 | -0.03 | -0.83 | -0.72 | -1.06 |
| 2017 | -0.22 | 1.04 | 0.76 | -1.31 | -2.00 | 1.04 | 0.76 |
| 2018 | -0.18 | 0.60 | 0.32 | -1.03 | -1.80 | 0.60 | 0.32 |
| 2019 | 0.22 | -0.38 | -0.63 | -0.16 | -1.01 | -0.38 | -0.63 |
| 2020 | 0.09 | -0.49 | -0.72 | -0.42 | -1.07 | -0.49 | -0.72 |
| 2021 | -0.02 | 0.12 | -0.14 | 0.27 | -0.32 | 0.12 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: -84% of the gross P&L (22% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.17% against 0.26%).
- Against the market: long side 0.39% a year (Sharpe 0.20), short side -0.14% (Sharpe -0.08; positive = its names lagged the market); long share 158%. Raw: long 8.26%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.04% | -0.03 | 0.21 |
| mid | 48% | 0.12% | 0.09 | 0.33 |
| high | 66% | 0.17% | 0.10 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.161% | 63.2% | 270 |
| TSLA@2010-06-29 | TSLA | 0.137% | 53.7% | 2505 |
| SAGE@2014-07-18 | SAGE | 0.128% | 50.1% | 1452 |
| VNDA@2006-04-12 | VNDA | 0.096% | 37.5% | 2062 |
| PBYI@2012-10-19 | PBYI | -0.086% | -33.5% | 1845 |
| ENDP@2004-01-02 | ENDP | -0.074% | -28.9% | 1865 |
| JUNO@2014-12-19 |  | 0.073% | 28.5% | 432 |
| WDAY@2012-10-12 | WDAY | 0.069% | 26.9% | 1846 |
| RDUS@2014-06-06 | RDUS | -0.061% | -24.0% | 1174 |
| TLRY@2018-07-19 | TLRY | -0.059% | -23.1% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00962 | 95.9% | 0.9228% | 36.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00874 | -92.8% | 0.8105% | 31.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00188 | 295.4% | -0.5555% | -21.8% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01112 | 49.0% | 0.5445% | 21.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00281 | 193.5% | 0.5438% | 21.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00579 | -87.3% | -0.5053% | -19.8% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00908 | -55.0% | 0.4996% | 19.6% |  |
| 2021-08-25 | PTIE@2004-01-02 | SAVA | 0.01530 | -31.4% | -0.4800% | -18.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00926 | -51.9% | 0.4799% | 18.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00921 | 51.2% | -0.4723% | -18.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 60% of the gross P&L (15% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.24% against -1.97%).
- Against the market: long side -0.52% a year (Sharpe -0.11), short side -1.44% (Sharpe -0.28; positive = its names lagged the market); long share 26%. Raw: long 7.04%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.50% | -0.17 | 0.19 |
| mid | 31% | -0.60% | -0.16 | 0.32 |
| high | 44% | -0.87% | -0.20 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.473% | -24.0% | 65 |
| VRX@2004-01-02 | BHC | -0.440% | 22.4% | 260 |
| EB@2018-09-20 | EB | 0.279% | -14.2% | 54 |
| AVII@2004-01-02 | SRPT | -0.270% | 13.7% | 279 |
| COHR@2004-01-02 | COHR | -0.265% | 13.5% | 161 |
| TSLA@2010-06-29 | TSLA | 0.242% | -12.3% | 522 |
| ICPT@2012-10-11 | ICPT | -0.221% | 11.3% | 250 |
| TK@2004-01-02 | TK | 0.218% | -11.1% | 63 |
| MDB@2017-10-19 | MDB | 0.201% | -10.2% | 54 |
| MDV@2006-03-15 | MDVN | 0.199% | -10.1% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.06728 | -92.8% | 6.2412% | -31.8% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.06825 | 51.2% | -3.4978% | 17.8% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.11734 | 17.9% | 2.1011% | -10.7% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.09883 | -21.0% | -2.0716% | 10.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02573 | 77.5% | 1.9953% | -10.2% |  |
| 2021-01-19 | COHR@2004-01-02 | COHR | -0.05840 | 29.7% | -1.7318% | 8.8% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.04625 | 35.7% | -1.6516% | 8.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.02939 | -55.7% | -1.6373% | 8.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01847 | 87.0% | 1.6072% | -8.2% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.16286 | 9.5% | 1.5549% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.03 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **93,865**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
