# r2_pm59_seasonality_resid__ctrl_raw_hit_y2to4

Control: hit rate over years 2-4 of the raw return (same form, no residual).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.74 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.42 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.63 | 0.42 |
| residual Sharpe after momentum and reversal | 0.60 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.46 |
| rank IC x 100 | 0.25 | 0.33 |
| IC t-stat | 3.84 | 4.20 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.32 |
| Sharpe, gross, best-net half-life | 0.20 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.60** | 0.02 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.60 | 0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.05 | 0.11 | -0.03 | -0.11 | 0.20 | 0.05 | 0.43 | 0.05 | -0.24 | -0.27 | -0.11 | -0.15 | 0.17 | 0.27 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 0.63 | -6.46% | 7.07% | 56.1% |
| 2 | -1.59 | 0.56 | -2.36% | 2.95% | 23.4% |
| 5 | -0.82 | 0.52 | -1.29% | 1.86% | 14.7% |
| 10 | -0.56 | 0.40 | -0.93% | 1.34% | 10.7% |
| 20 | -0.42 | 0.30 | -0.74% | 1.00% | 7.9% |
| 40 | -0.33 | 0.22 | -0.60% | 0.76% | 6.1% |
| 60 | -0.27 | 0.20 | -0.52% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.21 | 0.19 | 0.13 | 0.10 | 0.14 | 0.13 | 0.10 | 0.11 | 0.10 | 0.08 | 0.11 | 0.08 | 0.12 | 0.06 | 0.02 | 0.05 | 0.01 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.64 | -5.49 | 1.64 | -5.49 | 0.52 | -0.04 |
| 2013 | 0.28 | 1.55 | -6.46 | 1.55 | -6.46 | -1.05 | -1.80 |
| 2014 | 0.18 | 0.61 | -5.86 | 0.61 | -5.86 | 0.62 | 0.01 |
| 2015 | 0.54 | 2.76 | -2.83 | 2.76 | -2.83 | 1.56 | 0.97 |
| 2016 | 0.75 | 3.09 | -2.34 | 3.09 | -2.34 | -0.06 | -0.56 |
| 2017 | 0.81 | 2.46 | -3.51 | 2.46 | -3.51 | -0.39 | -1.00 |
| 2018 | 0.07 | -0.03 | -5.21 | -0.03 | -5.21 | -1.48 | -2.03 |
| 2019 | -0.17 | -0.90 | -6.17 | -0.90 | -6.17 | 0.47 | 0.02 |
| 2020 | 0.20 | -0.65 | -4.92 | -0.65 | -4.92 | 1.14 | 0.80 |
| 2021 | -0.25 | -1.91 | -5.74 | -1.91 | -5.74 | -0.01 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -84% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.91% against 0.86%).
- Against the market: long side 0.47% a year (Sharpe 0.59), short side 0.38% (Sharpe 0.43; positive = its names lagged the market); long share 56%. Raw: long 8.34%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.51% | 0.62 | 0.34 |
| mid | 43% | 0.37% | 0.48 | 0.33 |
| high | -2% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | -0.036% | -4.2% | 2517 |
| GME@2004-01-02 | GME | -0.036% | -4.2% | 2285 |
| CNQ@2004-01-02 | CNQ | -0.035% | -4.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.034% | 3.9% | 1520 |
| GTS@2007-12-07 | GTS | 0.033% | 3.8% | 2285 |
| W@2014-10-02 | W | 0.033% | 3.8% | 1073 |
| AVAN@2008-04-07 | CLDX | -0.032% | -3.7% | 921 |
| AKN@2004-11-24 | AKRX | 0.031% | 3.6% | 1761 |
| ITMN@2004-01-02 |  | 0.029% | 3.3% | 691 |
| WMIH@2015-09-28 | COOP | -0.028% | -3.3% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00200 | 112.4% | -0.2245% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00159 | 140.1% | 0.2231% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1979% | 2.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00212 | -89.9% | 0.1908% | 2.2% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00175 | 98.0% | -0.1713% | -2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00141 | 106.0% | 0.1494% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1219% | 1.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00164 | 72.9% | -0.1195% | -1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1111% | 1.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00134 | 82.0% | 0.1099% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.25 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **46,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
