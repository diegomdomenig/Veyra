# r2_ps3_rev_open_to_open__gap_faded

Minus z_on(t) where the open -> 15:30 move of t went against the gap (it began to fill), neutral elsewhere (mirror of __gap_held).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6359% / 13% / 612% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.79 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -2.41% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | -0.05 |
| residual Sharpe after momentum and reversal | 0.23 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.01 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 1.00 | 0.49 |
| P&L t-stat, gross, unsmoothed | -0.01 | -0.15 |
| Sharpe, gross, best-net half-life | -0.35 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.00 | **0.23** | -0.06 | -0.15 | 0.07 |
| unsmoothed (h0) | -0.00 | 0.23 | -0.06 | -0.15 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | -0.21 | 0.08 | -0.02 | -0.21 | -0.34 | 0.20 | -0.23 | 0.02 | 0.17 | 0.12 | 0.16 | 0.12 | -0.21 | 0.22 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.79 | -0.00 | -20.83% | 20.57% | 163.3% |
| 2 | -5.17 | -0.58 | -10.11% | 8.73% | 69.3% |
| 5 | -3.70 | -0.74 | -6.97% | 5.33% | 42.3% |
| 10 | -2.76 | -0.69 | -5.17% | 3.63% | 28.8% |
| 20 | -1.98 | -0.55 | -3.78% | 2.49% | 19.7% |
| 40 | -1.47 | -0.43 | -2.84% | 1.76% | 14.0% |
| 60 | -1.24 | -0.35 | -2.41% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | -0.03 | 0.02 | -0.04 | -0.02 | -0.11 | -0.03 | -0.08 | 0.12 | -0.04 | -0.13 | 0.08 | 0.01 | -0.16 | 0.02 | -0.16 | -0.01 | -0.01 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.42 | -14.64 | -0.42 | -14.64 | -0.05 | -1.09 |
| 2013 | 0.04 | -1.82 | -17.52 | -1.82 | -17.52 | -0.20 | -1.63 |
| 2014 | 0.40 | 0.83 | -11.56 | 0.83 | -11.56 | 1.07 | 0.12 |
| 2015 | 0.11 | -0.40 | -9.65 | -0.40 | -9.65 | -0.79 | -1.67 |
| 2016 | -0.06 | 0.32 | -9.75 | 0.32 | -9.75 | 1.23 | 0.31 |
| 2017 | 0.20 | 0.79 | -10.57 | 0.79 | -10.57 | -0.04 | -1.37 |
| 2018 | -0.01 | -0.66 | -12.11 | -0.66 | -12.11 | 2.35 | 1.15 |
| 2019 | -0.13 | 1.03 | -9.26 | 1.03 | -9.26 | 0.24 | -0.81 |
| 2020 | 0.42 | 0.13 | -4.53 | 0.13 | -4.53 | -2.09 | -2.66 |
| 2021 | -0.17 | -0.39 | -7.51 | -0.39 | -7.51 | -2.38 | -3.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.00

- Top 1% of name-days: 6359% of the gross P&L (13% of the absolute contributions); top 10 names: 612%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.17% against -0.01%).
- Against the market: long side 0.29% a year (Sharpe 0.22), short side -0.30% (Sharpe -0.21; positive = its names lagged the market); long share -2656%. Raw: long 8.18%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9147% | -0.99% | -0.75 | 0.34 |
| mid | -2725% | 0.29% | 0.23 | 0.34 |
| high | -6322% | 0.68% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.055% | -511.0% | 481 |
| NVAX@2004-01-02 | NVAX | 0.047% | -432.1% | 524 |
| ITMN@2004-01-02 | ITMN | -0.044% | 410.9% | 358 |
| ACAD@2004-05-27 | ACAD | -0.043% | 398.3% | 1196 |
| ITCI@2014-01-31 | ITCI | -0.041% | 381.6% | 807 |
| KOSS@2004-01-02 | KOSS | -0.039% | 363.2% | 90 |
| ESPR@2013-06-26 | ESPR | -0.037% | 345.9% | 922 |
| BAS@2005-12-09 | BAS | 0.037% | -345.7% | 717 |
| UAUA@2006-02-02 | UAL | -0.037% | 340.4% | 1298 |
| SM@2004-01-02 | SM | 0.037% | -339.4% | 1196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00251 | 170.8% | -0.4280% | 395.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00201 | 193.5% | -0.3885% | 359.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00414 | 68.6% | -0.2837% | 262.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00278 | 95.2% | -0.2644% | 244.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00253 | 99.8% | 0.2528% | -233.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00416 | 59.8% | -0.2488% | 230.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00428 | -55.0% | 0.2353% | -217.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00357 | 61.9% | -0.2210% | 204.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00151 | 146.0% | -0.2201% | 203.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00206 | 106.0% | -0.2188% | 202.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.10 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **6,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
