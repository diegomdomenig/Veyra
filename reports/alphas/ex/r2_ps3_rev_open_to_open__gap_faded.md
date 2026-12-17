# r2_ps3_rev_open_to_open__gap_faded

Minus z_on(t) where the open -> 15:30 move of t went against the gap (it began to fill), neutral elsewhere (mirror of __gap_held).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -477% / 13% / -50% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.66 |
| Sharpe, net, traded one session later | -1.18 |
| Sharpe, net of the cost model ($100M) | -2.67 |
| annual return, net of 5 bps | -2.32% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.04 |
| residual Sharpe after momentum and reversal | 0.28 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.00 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 1.10 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.13 |
| Sharpe, gross, best-net half-life | -0.30 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.18 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.28** | -0.05 | -0.15 | 0.07 |
| unsmoothed (h0) | 0.05 | 0.28 | -0.05 | -0.15 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.08 | -0.23 | 0.09 | -0.01 | -0.23 | -0.34 | 0.22 | -0.25 | 0.03 | 0.12 | 0.11 | 0.17 | 0.13 | -0.23 | 0.25 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.66 | 0.05 | -20.68% | 20.56% | 163.2% |
| 2 | -5.08 | -0.51 | -9.98% | 8.72% | 69.2% |
| 5 | -3.63 | -0.68 | -6.86% | 5.32% | 42.2% |
| 10 | -2.70 | -0.64 | -5.07% | 3.62% | 28.7% |
| 20 | -1.92 | -0.50 | -3.68% | 2.48% | 19.7% |
| 40 | -1.40 | -0.37 | -2.72% | 1.76% | 13.9% |
| 60 | -1.18 | -0.30 | -2.32% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | -0.02 | -0.00 | -0.04 | 0.00 | -0.11 | -0.01 | -0.07 | 0.13 | -0.06 | -0.12 | 0.10 | 0.01 | -0.17 | 0.03 | -0.18 | -0.01 | -0.01 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.07 | -14.36 | -0.07 | -14.36 | 0.16 | -0.87 |
| 2013 | 0.02 | -1.80 | -17.55 | -1.80 | -17.55 | -0.06 | -1.47 |
| 2014 | 0.39 | 0.90 | -11.41 | 0.90 | -11.41 | 1.41 | 0.48 |
| 2015 | 0.15 | -0.41 | -9.64 | -0.41 | -9.64 | -0.62 | -1.49 |
| 2016 | -0.05 | 0.47 | -9.60 | 0.47 | -9.60 | 1.10 | 0.18 |
| 2017 | 0.11 | 0.70 | -10.53 | 0.70 | -10.53 | -0.16 | -1.45 |
| 2018 | 0.02 | -0.59 | -12.06 | -0.59 | -12.06 | 2.29 | 1.10 |
| 2019 | -0.09 | 0.97 | -9.35 | 0.97 | -9.35 | 0.10 | -0.96 |
| 2020 | 0.49 | 0.22 | -4.34 | 0.22 | -4.34 | -2.04 | -2.62 |
| 2021 | -0.19 | -0.34 | -7.43 | -0.34 | -7.43 | -2.32 | -3.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -477% of the gross P&L (13% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.30% against 0.13%).
- Against the market: long side 0.38% a year (Sharpe 0.29), short side -0.25% (Sharpe -0.17; positive = its names lagged the market); long share 290%. Raw: long 8.23%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -704% | -0.91% | -0.69 | 0.35 |
| mid | 205% | 0.27% | 0.21 | 0.33 |
| high | 599% | 0.78% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.053% | 41.0% | 483 |
| NVAX@2004-01-02 | NVAX | 0.048% | 37.2% | 522 |
| ACAD@2004-05-27 | ACAD | -0.043% | -33.2% | 1196 |
| ITMN@2004-01-02 | ITMN | -0.042% | -32.2% | 359 |
| KOSS@2004-01-02 | KOSS | -0.041% | -31.4% | 91 |
| ITCI@2014-01-31 | ITCI | -0.040% | -30.9% | 806 |
| ESPR@2004-01-02 | ESPR | -0.038% | -29.1% | 916 |
| SM@2004-01-02 | SM | 0.037% | 28.5% | 1197 |
| BAS@2005-12-09 | BAS | 0.036% | 27.8% | 712 |
| UAUA@2006-02-02 | UAL | -0.036% | -27.4% | 1298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00234 | 170.8% | -0.3996% | -30.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00198 | 193.5% | -0.3839% | -29.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00407 | 68.6% | -0.2791% | -21.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00273 | 95.2% | -0.2598% | -20.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00249 | 99.8% | 0.2480% | 19.1% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00414 | 59.8% | -0.2475% | -19.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00420 | -55.0% | 0.2311% | 17.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00361 | 61.9% | -0.2234% | -17.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00151 | 146.0% | -0.2202% | -17.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00203 | 106.0% | -0.2148% | -16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.12 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **1,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
