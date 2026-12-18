# r2_pm59_seasonality_resid__hit_y2to4_cal

Hit rate over years 2-4, calendar-date windows.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.71 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.57 |
| residual Sharpe after momentum and reversal | 0.70 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.62 |
| rank IC x 100 | 0.33 | 0.46 |
| IC t-stat | 4.63 | 5.75 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.85 |
| Sharpe, gross, best-net half-life | 0.22 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.70** | 0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.73 | 0.70 | 0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.06 | 0.09 | -0.03 | -0.04 | 0.31 | 0.02 | 0.51 | 0.03 | -0.31 | -0.37 | -0.20 | -0.26 | 0.26 | 0.38 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.71 | 0.73 | -3.73% | 4.48% | 35.6% |
| 2 | -1.08 | 0.68 | -1.63% | 2.40% | 19.0% |
| 5 | -0.65 | 0.52 | -1.04% | 1.63% | 12.9% |
| 10 | -0.50 | 0.37 | -0.85% | 1.22% | 9.7% |
| 20 | -0.37 | 0.28 | -0.68% | 0.93% | 7.4% |
| 40 | -0.27 | 0.23 | -0.52% | 0.71% | 5.7% |
| 60 | -0.21 | 0.22 | -0.42% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.23 | 0.18 | 0.12 | 0.15 | 0.12 | 0.10 | 0.07 | 0.05 | 0.09 | 0.09 | 0.05 | 0.06 | 0.03 | 0.03 | 0.02 | -0.01 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.50 | -3.39 | 1.50 | -3.39 | 0.13 | -0.45 |
| 2013 | 0.39 | 1.80 | -3.06 | 1.80 | -3.06 | -1.42 | -2.13 |
| 2014 | -0.01 | 0.27 | -3.69 | 0.27 | -3.69 | 0.69 | 0.10 |
| 2015 | 0.57 | 2.89 | -0.89 | 2.89 | -0.89 | 2.04 | 1.47 |
| 2016 | 0.71 | 0.90 | -2.34 | 0.90 | -2.34 | -1.46 | -1.85 |
| 2017 | 0.98 | 3.42 | -0.39 | 3.42 | -0.39 | 0.87 | 0.39 |
| 2018 | 0.31 | 1.07 | -2.78 | 1.07 | -2.78 | -0.92 | -1.45 |
| 2019 | 0.29 | -0.08 | -3.82 | -0.08 | -3.82 | 0.45 | 0.03 |
| 2020 | 0.09 | -0.26 | -2.68 | -0.26 | -2.68 | 1.41 | 1.10 |
| 2021 | -0.45 | -1.82 | -4.32 | -1.82 | -4.32 | -0.00 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -53% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.04% against 1.00%).
- Against the market: long side 0.50% a year (Sharpe 0.66), short side 0.49% (Sharpe 0.54; positive = its names lagged the market); long share 51%. Raw: long 8.37%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.39% | 0.50 | 0.33 |
| mid | 41% | 0.41% | 0.51 | 0.33 |
| high | 20% | 0.20% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -6.4% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.032% | -3.2% | 1320 |
| HOME@2016-08-04 |  | -0.031% | -3.1% | 380 |
| WATT@2014-03-28 | WATT | -0.029% | -2.9% | 550 |
| AIMT@2015-08-06 |  | 0.028% | 2.8% | 569 |
| SDRL@2010-04-15 | SDRL | 0.027% | 2.7% | 834 |
| CWEI@2004-01-02 |  | -0.027% | -2.7% | 1340 |
| BW@2004-01-02 | MTRN | -0.027% | -2.7% | 2517 |
| W@2014-10-02 | W | 0.027% | 2.7% | 1074 |
| EROS@2013-11-13 | EROS | -0.026% | -2.6% | 664 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00118 | 170.8% | 0.2023% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1759% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00118 | 146.0% | 0.1721% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1676% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00113 | 140.1% | 0.1578% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 130.4% | -0.1530% | -1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00152 | 98.0% | -0.1489% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1386% | -1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00144 | -89.9% | 0.1295% | 1.3% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00122 | 103.9% | -0.1273% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.35 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **45,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
