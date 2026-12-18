# r2_nw2_news_day_continuation__1530_news_id

[1530] as __1530_id on any non-LIST article known by 15:30 of t (not earnings).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 17% / 29% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.60% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.19 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.19 |
| residual Sharpe after momentum and reversal | 0.43 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.21 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -1.15 | -0.92 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.66 |
| Sharpe, gross, best-net half-life | 0.27 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.43** | 0.21 | -0.18 | 0.33 |
| unsmoothed (h0) | 0.04 | 0.43 | 0.02 | -0.50 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.26 | 0.00 | 0.11 | -0.07 | -0.17 | 0.43 | 0.32 | 0.19 | 0.20 | -0.22 | -0.28 | -0.18 | -0.21 | 0.14 | 0.39 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.38 | 0.04 | -9.93% | 9.83% | 78.0% |
| 2 | -1.60 | -0.03 | -5.06% | 4.72% | 37.4% |
| 5 | -1.22 | -0.02 | -3.14% | 2.84% | 22.5% |
| 10 | -0.94 | -0.01 | -2.12% | 1.84% | 14.6% |
| 20 | -0.61 | 0.09 | -1.26% | 1.21% | 9.6% |
| 40 | -0.33 | 0.23 | -0.65% | 0.85% | 6.8% |
| 60 | -0.22 | 0.27 | -0.44% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | 0.03 | 0.05 | -0.03 | -0.06 | -0.04 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | 0.01 | 0.07 | 0.05 | 0.03 | 0.01 | -0.02 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.37 | -0.17 | -0.21 | -3.23 | 0.37 | -0.17 |
| 2013 | -0.11 | -0.55 | -1.23 | -0.46 | -4.34 | -0.55 | -1.23 |
| 2014 | -0.26 | 0.52 | -0.10 | -0.49 | -4.11 | 0.52 | -0.10 |
| 2015 | 0.09 | 0.72 | 0.18 | -0.03 | -2.68 | 0.72 | 0.18 |
| 2016 | -0.04 | -1.23 | -1.91 | -0.53 | -3.25 | -1.23 | -1.91 |
| 2017 | 0.01 | 1.82 | 1.16 | 1.08 | -1.68 | 1.82 | 1.16 |
| 2018 | -0.18 | 1.67 | 1.15 | 0.30 | -2.82 | 1.67 | 1.15 |
| 2019 | 0.08 | -0.02 | -0.60 | 1.15 | -1.51 | -0.02 | -0.60 |
| 2020 | -0.27 | -0.26 | -0.56 | -1.09 | -2.39 | -0.26 | -0.56 |
| 2021 | 0.10 | 0.29 | -0.16 | 1.32 | -0.88 | 0.29 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -35% of the gross P&L (17% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.42% against 0.54%).
- Against the market: long side -0.06% a year (Sharpe -0.04), short side 0.60% (Sharpe 0.39; positive = its names lagged the market); long share -12%. Raw: long 7.81%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.57% | 0.63 | 0.25 |
| mid | 41% | 0.22% | 0.22 | 0.32 |
| high | -46% | -0.25% | -0.20 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BODY@2010-10-15 | BODY | 0.104% | 19.2% | 399 |
| CLVS@2011-11-16 | CLVS | 0.075% | 13.7% | 1866 |
| AVII@2004-01-02 | SRPT | -0.073% | -13.4% | 2326 |
| LYFT@2019-03-29 | LYFT | -0.058% | -10.6% | 442 |
| MNK@2013-07-01 | MNK | 0.056% | 10.4% | 1295 |
| NVAX@2004-01-02 | NVAX | 0.054% | 9.9% | 978 |
| ROKU@2017-09-28 | ROKU | -0.053% | -9.7% | 819 |
| PLUG@2004-01-02 | PLUG | 0.052% | 9.5% | 442 |
| GERN@2004-01-02 | GERN | 0.051% | 9.4% | 64 |
| DTIL@2019-03-28 | DTIL | -0.050% | -9.2% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.01928 | -48.6% | 0.9361% | 17.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.02357 | -21.1% | 0.4962% | 9.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00781 | -62.9% | 0.4914% | 9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00138 | 295.4% | -0.4084% | -7.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00639 | 61.6% | 0.3937% | 7.2% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | -0.01560 | -21.0% | 0.3270% | 6.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00311 | 103.9% | 0.3227% | 5.9% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.01412 | -22.6% | 0.3184% | 5.9% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01036 | -30.0% | -0.3106% | -5.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00412 | 71.9% | -0.2964% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 1015% of the gross P&L (16% of the absolute contributions); top 10 names: 400%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.30% against 0.15%).
- Against the market: long side -0.50% a year (Sharpe -0.17), short side 0.65% (Sharpe 0.20; positive = its names lagged the market); long share -340%. Raw: long 7.38%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.03% | 0.01 | 0.18 |
| mid | -85% | -0.13% | -0.05 | 0.28 |
| high | 167% | 0.25% | 0.10 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.202% | 135.7% | 715 |
| MRNA@2018-12-07 | MRNA | 0.158% | 105.7% | 426 |
| NVAX@2004-01-02 | NVAX | 0.151% | 101.3% | 468 |
| ACAD@2004-05-27 | ACAD | -0.150% | -100.7% | 390 |
| HZNP@2011-07-28 | HZNP | -0.139% | -92.9% | 558 |
| ICPT@2012-10-11 | ICPT | 0.134% | 89.8% | 512 |
| RETA@2016-05-26 | RETA | 0.133% | 88.9% | 80 |
| BIIB@2004-01-02 | BIIB | -0.131% | -87.8% | 1129 |
| EBS@2006-11-15 | EBS | 0.120% | 80.8% | 433 |
| ACOR@2006-02-10 | ACOR | 0.118% | 78.8% | 373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.02098 | 52.9% | -1.1100% | -74.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00640 | 171.6% | -1.0977% | -73.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01355 | 68.1% | 0.9225% | 62.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01531 | -55.7% | -0.8529% | -57.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00630 | 134.8% | 0.8498% | 57.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01052 | 77.5% | -0.8156% | -54.8% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.04138 | 18.7% | 0.7718% | 51.8% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.01976 | -38.4% | -0.7587% | -51.0% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01305 | 57.0% | -0.7438% | -50.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00789 | 92.7% | -0.7319% | -49.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.04 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **25,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
