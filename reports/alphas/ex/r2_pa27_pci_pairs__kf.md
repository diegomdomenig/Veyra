# r2_pa27_pci_pairs__kf

PA27 with the exact Kalman likelihood (local grid around the Whittle fit) for the parameters, the selection and the filter.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.98 |
| residual Sharpe after momentum and reversal | 1.05 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.97 |
| rank IC x 100 | -0.07 | -0.10 |
| IC t-stat | -0.60 | -0.77 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.68 |
| Sharpe, gross, best-net half-life | 0.32 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.16 |
| best-net half-life | 40 | 20 |
| style R² | 0.65 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **1.05** | -0.20 | 0.30 | 0.50 |
| unsmoothed (h0) | 1.00 | 1.05 | -0.20 | 0.30 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.18 | -0.15 | -0.04 | 0.05 | 0.04 | -0.74 | -0.03 | -0.29 | -0.27 | 0.31 | 0.31 | 0.24 | 0.25 | -0.26 | 0.65 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 1.00 | -1.77% | 3.60% | 28.6% |
| 2 | -0.10 | 0.86 | -0.20% | 1.73% | 13.7% |
| 5 | -0.07 | 0.65 | -0.14% | 1.24% | 9.9% |
| 10 | -0.03 | 0.55 | -0.07% | 0.99% | 7.8% |
| 20 | -0.01 | 0.42 | -0.02% | 0.74% | 5.9% |
| 40 | -0.00 | 0.32 | -0.00% | 0.57% | 4.5% |
| 60 | -0.02 | 0.27 | -0.04% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.11 | -0.12 | -0.11 | -0.11 | -0.13 | -0.15 | -0.14 | -0.12 | -0.15 | -0.14 | -0.17 | -0.18 | -0.17 | -0.19 | -0.19 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.71 | 0.57 | 2.71 | 0.57 | 1.31 | 1.00 |
| 2013 | -0.02 | 1.28 | -2.52 | 1.28 | -2.52 | 0.50 | -0.09 |
| 2014 | -0.13 | -0.75 | -4.24 | -0.75 | -4.24 | -0.17 | -0.79 |
| 2015 | -0.55 | -0.65 | -3.40 | -0.65 | -3.40 | -1.13 | -1.58 |
| 2016 | 0.26 | 1.86 | -0.61 | 1.86 | -0.61 | 0.99 | 0.54 |
| 2017 | 0.19 | 1.94 | -1.06 | 1.94 | -1.06 | 0.66 | 0.13 |
| 2018 | -1.04 | -2.16 | -5.24 | -2.16 | -5.24 | -1.60 | -2.09 |
| 2019 | -0.09 | 0.56 | -1.76 | 0.56 | -1.76 | 1.59 | 1.21 |
| 2020 | 0.31 | 2.25 | 1.36 | 2.25 | 1.36 | 0.60 | 0.43 |
| 2021 | -0.09 | 1.19 | -0.54 | 1.19 | -0.54 | 0.04 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.06% against 2.08%).
- Against the market: long side 1.46% a year (Sharpe 0.93), short side 0.62% (Sharpe 0.42; positive = its names lagged the market); long share 70%. Raw: long 9.34%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.93% | 1.01 | 0.28 |
| mid | 17% | 0.35% | 0.37 | 0.33 |
| high | 38% | 0.80% | 0.75 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.061% | 2.9% | 1281 |
| PVAC@2016-12-28 | PVAC | 0.042% | 2.0% | 374 |
| UAUA@2006-02-02 | UAL | 0.037% | 1.8% | 2412 |
| SAH@2004-01-02 | SAH | 0.036% | 1.7% | 2191 |
| ADNT@2016-10-31 | ADNT | -0.035% | -1.7% | 709 |
| GPRE@2006-03-15 | GPRE | 0.034% | 1.7% | 735 |
| ERI@2014-09-22 | CZR | -0.034% | -1.6% | 774 |
| PLCE@2004-01-02 | PLCE | -0.034% | -1.6% | 1195 |
| LNC@2004-01-02 | LNC | 0.033% | 1.6% | 2515 |
| TGI@2004-01-02 | TGI | 0.033% | 1.6% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00222 | 119.6% | 0.2659% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00149 | 146.0% | 0.2173% | 1.0% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00476 | 38.1% | -0.1814% | -0.9% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00484 | 35.1% | 0.1703% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00179 | 92.6% | -0.1655% | -0.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00198 | -82.8% | 0.1641% | 0.8% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00245 | -64.1% | -0.1574% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00188 | 83.0% | 0.1559% | 0.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00234 | 66.0% | -0.1546% | -0.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00229 | 66.3% | -0.1521% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.10 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **67,699**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
