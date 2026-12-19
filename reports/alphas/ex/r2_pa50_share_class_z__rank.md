# r2_pa50_share_class_z__rank

Control: PA50 with the evaluator's rank transform instead of z.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 9% / 122% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0140 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -3.92 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 48.6% |
| cost-model cost a year | 43.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 3.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.48.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.20 |
| residual Sharpe after momentum and reversal | 0.43 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.20 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.49 | 0.65 |
| Sharpe, gross, best-net half-life | 0.47 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.43** | 0.04 | 0.08 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.43 | 0.04 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.03 | 0.01 | 0.01 | 0.05 | 0.04 | -0.07 | 0.04 | -0.03 | 0.02 | 0.00 | -0.00 | -0.01 | 0.02 | 0.01 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.47 | -1.80% | 6.12% | 48.6% |
| 2 | -0.28 | -0.01 | -2.77% | 2.45% | 19.5% |
| 5 | -0.41 | -0.23 | -4.04% | 1.50% | 11.9% |
| 10 | -0.39 | -0.26 | -3.90% | 1.08% | 8.5% |
| 20 | -0.38 | -0.28 | -3.99% | 0.81% | 6.4% |
| 40 | -0.24 | -0.15 | -2.54% | 0.65% | 5.1% |
| 60 | -0.24 | -0.16 | -2.55% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.05 | -0.76 | 0.05 | -0.76 | 0.05 | -0.76 |
| 2013 | nan | -0.72 | -1.33 | -0.72 | -1.33 | -0.72 | -1.33 |
| 2014 | nan | 0.11 | -0.75 | 0.11 | -0.75 | 0.11 | -0.75 |
| 2015 | nan | -0.35 | -0.98 | -0.35 | -0.98 | -0.35 | -0.98 |
| 2016 | nan | -0.26 | -1.02 | -0.26 | -1.02 | -0.26 | -1.02 |
| 2017 | nan | 1.42 | 0.53 | 1.42 | 0.53 | 1.42 | 0.53 |
| 2018 | nan | 2.08 | 1.48 | 2.08 | 1.48 | 2.08 | 1.48 |
| 2019 | nan | 1.32 | 0.69 | 1.32 | 0.69 | 1.32 | 0.69 |
| 2020 | nan | 1.05 | 0.53 | 1.05 | 0.53 | 1.05 | 0.53 |
| 2021 | nan | -0.35 | -0.83 | -0.35 | -0.83 | -0.35 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 19% of the gross P&L (9% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 4.61% against 4.57%).
- Against the market: long side 1.52% a year (Sharpe 0.21), short side 3.07% (Sharpe 0.39; positive = its names lagged the market); long share 33%. Raw: long 9.40%, short -4.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.54% | 0.39 | 0.07 |
| mid | 39% | 1.79% | 0.33 | 0.23 |
| high | 27% | 1.24% | 0.15 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.092% | 45.8% | 1331 |
| LILAK@2015-07-02 | LILAK | 1.372% | 30.0% | 1211 |
| NWS.A@2004-11-12 |  | 1.089% | 23.8% | 1725 |
| LBTYK@2005-09-07 | LBTYK | -0.995% | -21.8% | 1760 |
| DISCA@2005-07-21 | DISCA | -0.948% | -20.7% | 2336 |
| BRK.B@2004-01-02 | BRK.B | 0.837% | 18.3% | 2319 |
| LGF@2004-01-02 | LGF.A | 0.642% | 14.0% | 959 |
| UAA@2016-12-07 | UAA | 0.530% | 11.6% | 977 |
| LMC.B@2004-01-02 |  | 0.488% | 10.7% | 222 |
| LBRDK@2014-11-05 | LBRDK | 0.453% | 9.9% | 1461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.25000 | 31.7% | -7.9158% | -17.3% |  |
| 2018-11-07 | Z@2011-07-20 | Z | 0.15278 | -26.9% | -4.1135% | -9.0% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.14286 | 26.4% | 3.7671% | 8.3% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.14000 | -26.9% | -3.7629% | -8.2% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.14286 | 22.1% | -3.1517% | -6.9% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.15278 | -18.9% | 2.8908% | 6.3% |  |
| 2020-02-20 | Z@2011-07-20 | Z | 0.15278 | 16.8% | 2.5692% | 5.6% |  |
| 2021-11-03 | Z@2011-07-20 | Z | -0.09524 | -24.9% | 2.3733% | 5.2% |  |
| 2020-02-11 | UAA@2016-12-07 | UAA | -0.12500 | -18.9% | 2.3594% | 5.2% |  |
| 2020-03-16 | LBRDK@2014-11-05 | LBRDK | -0.14286 | -15.8% | 2.2633% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
