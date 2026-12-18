# r2_pm59_seasonality_resid__hit_y2to4_n42

Hit rate over years 2-4 on the coming 42-session window.

Family PM, catalogue idea PM59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.29** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.26 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.19 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 11% / -20% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.62 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -2.71% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.98% / -0.93% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.29 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.29 | -0.06 |
| residual Sharpe after momentum and reversal | -0.26 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.19 | 0.06 |
| rank IC x 100 | 0.02 | 0.28 |
| IC t-stat | 0.09 | 1.31 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.08 |
| Sharpe, gross, best-net half-life | -0.67 | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.29 | **-0.26** | -0.09 | 0.03 | 0.06 |
| unsmoothed (h0) | -0.29 | -0.26 | -0.09 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.27 | 0.11 | 0.18 | 0.05 | 0.08 | -0.32 | -0.03 | 0.38 | -0.26 | -0.36 | -0.55 | -0.28 | -0.43 | 0.17 | 0.60 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.62 | -0.29 | -5.27% | 4.43% | 35.2% |
| 2 | -1.40 | -0.41 | -3.17% | 1.98% | 15.7% |
| 5 | -1.19 | -0.55 | -2.86% | 1.27% | 10.1% |
| 10 | -1.15 | -0.68 | -2.94% | 0.94% | 7.5% |
| 20 | -1.16 | -0.80 | -3.15% | 0.73% | 5.8% |
| 40 | -1.12 | -0.82 | -3.16% | 0.59% | 4.7% |
| 60 | -0.94 | -0.67 | -2.71% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.11 | -0.02 | 0.03 | 0.09 | 0.13 | -0.01 | 0.02 | 0.10 | 0.16 | 0.04 | 0.08 | 0.06 | 0.12 | 0.03 | 0.08 | 0.07 | 0.09 | 0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.18 | -0.87 | -2.79 | -0.87 | -2.79 | -1.03 | -1.24 |
| 2023 | 0.21 | 0.64 | -2.54 | 0.64 | -2.54 | -0.00 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.29

- Top 1% of name-days: 87% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.38% against -0.58%).
- Against the market: long side 0.23% a year (Sharpe 0.24), short side -0.81% (Sharpe -0.52; positive = its names lagged the market); long share -40%. Raw: long 1.13%, short -1.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | 0.50% | 0.54 | 0.34 |
| mid | 189% | -1.11% | -1.25 | 0.33 |
| high | -4% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.152% | 26.0% | 501 |
| RETA@2016-05-26 |  | -0.143% | 24.5% | 439 |
| AMC@2013-12-18 | AMC | 0.114% | -19.4% | 417 |
| APPY@2007-08-28 | RIOT | 0.113% | -19.4% | 421 |
| FRC@2010-12-09 |  | 0.099% | -17.0% | 333 |
| CVNA@2017-04-28 | CVNA | 0.094% | -16.1% | 481 |
| TDS@2004-01-02 | TDS | -0.086% | 14.7% | 501 |
| WIX@2013-11-06 | WIX | -0.081% | 13.9% | 501 |
| NAKD@2015-12-18 | CENN | 0.080% | -13.8% | 20 |
| TGTX@2013-05-30 | TGTX | 0.079% | -13.5% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00129 | 198.9% | -0.2576% | 22.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00129 | 135.8% | -0.1752% | 15.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00052 | 268.1% | -0.1383% | 11.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00053 | 259.7% | 0.1375% | -11.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00131 | 93.9% | -0.1234% | 10.6% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00145 | 71.8% | -0.1045% | 9.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00116 | 82.8% | 0.0959% | -8.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00113 | -80.4% | -0.0908% | 7.8% | yes |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00097 | 87.8% | -0.0851% | 7.3% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00114 | -70.5% | -0.0802% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.30 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **3,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
