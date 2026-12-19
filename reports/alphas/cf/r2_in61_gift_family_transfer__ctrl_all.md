# r2_in61_gift_family_transfer__ctrl_all

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) of any recipient (the old all-gifts reading); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.92 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.08 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 183% / 12% / 6% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.64 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.67 | 0.47 |
| residual Sharpe after momentum and reversal | 0.92 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.77 |
| rank IC x 100 | -0.06 | 0.54 |
| IC t-stat | -0.37 | 2.84 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.63 |
| Sharpe, gross, best-net half-life | 0.96 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.32 |
| best-net half-life | 10 | 10 |
| style R² | 0.31 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.96 | **0.92** | 0.05 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.67 | 0.61 | 0.06 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.15 | 0.20 | 0.15 | 0.03 | 0.01 | 0.17 | -0.02 | 0.25 | -0.16 | -0.26 | -0.38 | -0.05 | -0.35 | 0.23 | 0.31 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.67 | 0.09% | 0.47% | 3.8% |
| 2 | 0.26 | 0.80 | 0.32% | 0.40% | 3.2% |
| 5 | 0.38 | 0.90 | 0.46% | 0.38% | 3.0% |
| 10 | 0.45 | 0.96 | 0.53% | 0.36% | 2.8% |
| 20 | 0.43 | 0.92 | 0.51% | 0.34% | 2.7% |
| 40 | 0.25 | 0.72 | 0.30% | 0.32% | 2.5% |
| 60 | 0.17 | 0.63 | 0.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | -0.02 | -0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.00 | 0.01 | 0.00 | 0.02 | 0.03 | 0.01 | -0.02 | -0.00 | 0.01 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | -0.38 | -0.91 | -0.63 | -1.24 | -0.38 | -0.91 |
| 2023 | 0.00 | 2.34 | 1.85 | 2.04 | 1.46 | 2.34 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.96

- Top 1% of name-days: 183% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.26% against 1.14%).
- Against the market: long side 0.57% a year (Sharpe 0.44), short side 0.57% (Sharpe 0.79; positive = its names lagged the market); long share 50%. Raw: long 1.47%, short -0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.41% | 0.59 | 0.24 |
| mid | 86% | 0.98% | 1.19 | 0.31 |
| high | -22% | -0.25% | -0.24 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.121% | 10.6% | 501 |
| APP@2021-04-15 | APP | 0.117% | 10.2% | 438 |
| AEHR@2004-01-02 | AEHR | -0.114% | -10.0% | 501 |
| CTRA@2018-11-09 | AMR | 0.106% | 9.3% | 461 |
| CENX@2004-01-02 | CENX | 0.093% | 8.2% | 480 |
| BTAI@2018-03-08 | BTAI | -0.088% | -7.7% | 419 |
| BLNK@2018-02-14 | BLNK | -0.084% | -7.4% | 419 |
| BIGC@2020-08-05 | BIGC | -0.083% | -7.3% | 501 |
| QNST@2010-02-11 | QNST | 0.082% | 7.2% | 501 |
| ENPH@2012-03-30 | ENPH | -0.081% | -7.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00139 | 87.8% | 0.1222% | 5.4% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00209 | -53.4% | -0.1114% | -4.9% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00160 | -63.8% | -0.1019% | -4.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00115 | 68.4% | 0.0786% | 3.5% |  |
| 2022-11-02 | OMCL@2004-01-02 | OMCL | 0.00222 | -34.5% | -0.0767% | -3.4% |  |
| 2022-11-04 | TWLO@2016-06-23 | TWLO | 0.00205 | -34.6% | -0.0710% | -3.1% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.00212 | 33.2% | 0.0706% | 3.1% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00130 | 53.7% | 0.0696% | 3.1% |  |
| 2022-11-01 | VRNS@2014-02-28 | VRNS | 0.00196 | -35.5% | -0.0696% | -3.1% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00126 | 54.0% | 0.0683% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 256% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.93% against 0.81%).
- Against the market: long side 0.32% a year (Sharpe 0.24), short side 0.50% (Sharpe 0.67; positive = its names lagged the market); long share 39%. Raw: long 1.21%, short -0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.29% | 0.43 | 0.24 |
| mid | 105% | 0.85% | 1.06 | 0.31 |
| high | -41% | -0.33% | -0.32 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.125% | 15.3% | 501 |
| APP@2021-04-15 | APP | 0.106% | 13.1% | 438 |
| AEHR@2004-01-02 | AEHR | -0.103% | -12.7% | 501 |
| CTRA@2018-11-09 | AMR | 0.103% | 12.7% | 461 |
| QNST@2010-02-11 | QNST | 0.086% | 10.6% | 501 |
| SKYW@2004-01-02 | SKYW | 0.082% | 10.0% | 501 |
| ENPH@2012-03-30 | ENPH | -0.081% | -10.0% | 501 |
| BLNK@2018-02-14 | BLNK | -0.079% | -9.8% | 419 |
| CDLX@2018-02-09 | CDLX | -0.077% | -9.5% | 293 |
| BIGC@2020-08-05 | BIGC | -0.075% | -9.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00148 | 87.8% | 0.1297% | 8.0% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00200 | -53.4% | -0.1071% | -6.6% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00150 | -63.8% | -0.0959% | -5.9% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00115 | 68.4% | 0.0786% | 4.9% |  |
| 2022-11-02 | OMCL@2004-01-02 | OMCL | 0.00222 | -34.5% | -0.0766% | -4.7% |  |
| 2022-11-01 | VRNS@2014-02-28 | VRNS | 0.00204 | -35.5% | -0.0724% | -4.5% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.00213 | 33.2% | 0.0707% | 4.4% |  |
| 2022-11-04 | TWLO@2016-06-23 | TWLO | 0.00203 | -34.6% | -0.0704% | -4.4% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | 0.00167 | -41.0% | -0.0687% | -4.2% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | 0.00150 | -44.7% | -0.0673% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.21 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **6,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
