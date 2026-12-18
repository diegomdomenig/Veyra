# r2_fs29_cover_vs_bs_gap__active

Diagnostic: 1 where |X| > 0.03% (the count moved after the quarter end), 0 where it did not, filers in the 42-session hold.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 14% / 42% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | -0.0053 / -2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.49 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.39 | 0.24 |
| residual Sharpe after momentum and reversal | 0.40 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.56 |
| rank IC x 100 | -0.00 | 0.10 |
| IC t-stat | -0.02 | 1.03 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.76 |
| Sharpe, gross, best-net half-life | 0.45 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.40** | 0.10 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.39 | 0.29 | 0.10 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.24 | -0.04 | -0.01 | 0.15 | 0.38 | -0.05 | 0.33 | -0.04 | -0.28 | -0.33 | -0.27 | -0.31 | 0.27 | 0.29 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.39 | -1.43% | 1.93% | 15.3% |
| 2 | -0.55 | 0.49 | -1.02% | 1.67% | 13.2% |
| 5 | -0.57 | 0.45 | -0.94% | 1.43% | 11.4% |
| 10 | -0.32 | 0.44 | -0.47% | 0.87% | 6.9% |
| 20 | 0.01 | 0.43 | 0.01% | 0.41% | 3.2% |
| 40 | 0.07 | 0.44 | 0.11% | 0.36% | 2.8% |
| 60 | 0.09 | 0.45 | 0.15% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.06 | 0.06 | 0.06 | 0.11 | 0.07 | 0.12 | 0.09 | 0.07 | 0.07 | 0.08 | 0.07 | 0.03 | -0.00 | -0.08 | -0.08 | -0.12 | -0.07 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.96 | -0.02 | 0.43 | -0.61 | -1.01 | -1.40 |
| 2013 | 0.06 | -0.35 | -1.53 | -0.15 | -1.42 | 1.35 | 0.89 |
| 2014 | 0.43 | 1.19 | -0.00 | 1.11 | -0.09 | 1.07 | 0.71 |
| 2015 | 0.01 | 2.18 | 1.09 | 1.52 | 0.30 | 1.39 | 1.04 |
| 2016 | -0.11 | -0.10 | -1.17 | 0.08 | -1.10 | 0.66 | 0.29 |
| 2017 | -0.15 | -0.67 | -1.88 | -0.58 | -1.90 | 0.44 | 0.06 |
| 2018 | 0.29 | 0.49 | -0.88 | 0.69 | -0.68 | 0.39 | 0.00 |
| 2019 | -0.55 | -0.39 | -1.61 | -1.58 | -2.85 | -0.14 | -0.52 |
| 2020 | -0.09 | 0.70 | -0.10 | 1.28 | 0.40 | 1.32 | 1.02 |
| 2021 | 0.01 | 0.60 | -0.22 | 0.48 | -0.39 | -1.05 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: -14% of the gross P&L (14% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.77% against 0.90%).
- Against the market: long side 1.16% a year (Sharpe 0.67), short side -0.26% (Sharpe -0.17; positive = its names lagged the market); long share 129%. Raw: long 9.02%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.18% | -0.15 | 0.36 |
| mid | 96% | 0.86% | 0.72 | 0.35 |
| high | 25% | 0.22% | 0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MIK@2014-06-27 |  | 0.102% | 11.4% | 959 |
| GME@2004-01-02 | GME | 0.099% | 11.1% | 1638 |
| CVM@2004-01-02 | CVM | 0.097% | 10.9% | 221 |
| LTD@2004-01-02 |  | 0.096% | 10.8% | 1775 |
| AAPL@2004-01-02 | AAPL | -0.066% | -7.3% | 1792 |
| PBYI@2012-10-19 | PBYI | -0.065% | -7.3% | 1429 |
| SPWRA@2008-09-30 | SPWR | -0.061% | -6.9% | 1587 |
| ALNY@2004-05-28 | ALNY | 0.060% | 6.8% | 1845 |
| BLI@2004-01-02 | BIG | 0.060% | 6.7% | 1840 |
| PETS@2004-01-23 | PETS | 0.056% | 6.3% | 1599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.01305 | 72.5% | 0.9465% | 10.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00723 | 78.6% | -0.5686% | -6.4% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.01090 | -50.7% | 0.5526% | 6.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00363 | 134.8% | 0.4896% | 5.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01164 | 38.4% | 0.4475% | 5.0% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | 0.01218 | 35.4% | 0.4307% | 4.8% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00792 | -48.4% | 0.3838% | 4.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00124 | 281.1% | 0.3493% | 3.9% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01042 | -32.9% | 0.3425% | 3.8% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00703 | 47.5% | -0.3339% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -9% of the gross P&L (15% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.61% against 0.75%).
- Against the market: long side 1.03% a year (Sharpe 0.55), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share 135%. Raw: long 8.89%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.35% | -0.27 | 0.36 |
| mid | 86% | 0.65% | 0.49 | 0.34 |
| high | 60% | 0.45% | 0.44 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.133% | 17.6% | 1493 |
| LTD@2004-01-02 |  | 0.111% | 14.7% | 1620 |
| MIK@2014-06-27 |  | 0.109% | 14.4% | 879 |
| AVAV@2007-01-23 | AVAV | -0.092% | -12.2% | 1664 |
| CVM@2004-01-02 | CVM | 0.091% | 12.0% | 205 |
| SIG@2004-11-16 | SIG | 0.086% | 11.4% | 1671 |
| DBRN@2004-01-02 | ASNA | -0.086% | -11.4% | 854 |
| BLI@2004-01-02 | BIG | 0.078% | 10.3% | 1680 |
| URBN@2004-01-02 | URBN | -0.075% | -9.9% | 1679 |
| AAPL@2004-01-02 | AAPL | -0.075% | -9.9% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.01316 | 72.5% | 0.9544% | 12.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00189 | 281.1% | 0.5320% | 7.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00393 | 134.8% | 0.5297% | 7.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00546 | 96.0% | -0.5236% | -6.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | 0.01382 | 35.4% | 0.4885% | 6.5% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.01637 | -26.4% | 0.4318% | 5.7% |  |
| 2015-10-12 | ZFGN@2014-06-19 | ZFGN | -0.01205 | -35.6% | 0.4292% | 5.7% |  |
| 2021-01-27 | BLI@2004-01-02 | BIG | 0.02119 | 19.9% | 0.4210% | 5.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00294 | 140.1% | -0.4121% | -5.5% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.01251 | -32.5% | -0.4066% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.09 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **11,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
