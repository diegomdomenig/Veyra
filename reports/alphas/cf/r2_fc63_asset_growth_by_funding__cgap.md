# r2_fc63_asset_growth_by_funding__cgap

-max(capex_ttm - cfo_ttm, 0) / AX[4] (capex beyond internal funds), every name with cfo_ttm; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 e).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -162% / 12% / -21% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | -0.0184 / -3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 2.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.50 |
| residual Sharpe after momentum and reversal | 0.59 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.57 |
| rank IC x 100 | 0.57 | 1.22 |
| IC t-stat | 2.10 | 3.01 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.78 |
| Sharpe, gross, best-net half-life | 0.63 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.42 |
| best-net half-life | 0 | 0 |
| style R² | 0.74 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.59** | 0.16 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.63 | 0.59 | 0.16 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.30 | -0.48 | -0.02 | -0.16 | -0.30 | 0.21 | 0.01 | 0.01 | 0.29 | 0.22 | 0.34 | 0.80 | 0.42 | -0.14 | 0.74 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.63 | 1.45% | 0.46% | 3.7% |
| 2 | 0.39 | 0.58 | 1.34% | 0.40% | 3.2% |
| 5 | 0.37 | 0.55 | 1.27% | 0.38% | 3.0% |
| 10 | 0.37 | 0.55 | 1.30% | 0.37% | 3.0% |
| 20 | 0.37 | 0.54 | 1.30% | 0.37% | 2.9% |
| 40 | 0.36 | 0.53 | 1.29% | 0.37% | 2.9% |
| 60 | 0.34 | 0.50 | 1.23% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.54 | 0.53 | 0.54 | 0.53 | 0.51 | 0.53 | 0.51 | 0.50 | 0.52 | 0.53 | 0.56 | 0.54 | 0.53 | 0.52 | 0.50 | 0.51 | 0.54 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.46 | 1.02 | 0.84 | 1.02 | 0.84 | 1.02 | 0.84 |
| 2023 | 0.68 | 0.12 | -0.12 | 0.12 | -0.12 | 0.12 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -162% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.50% against 2.17%).
- Against the market: long side -0.09% a year (Sharpe -0.05), short side 2.20% (Sharpe 0.62; positive = its names lagged the market); long share -4%. Raw: long 0.84%, short 1.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.41% | 0.86 | 0.39 |
| mid | -0% | -0.01% | -0.01 | 0.34 |
| high | 35% | 0.77% | 0.81 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.185% | -8.5% | 314 |
| EVA@2015-04-29 | EVA | 0.162% | 7.5% | 378 |
| CVNA@2017-04-28 | CVNA | 0.150% | 6.9% | 481 |
| SNTA@2007-02-06 | MDGL | -0.136% | -6.3% | 501 |
| AEHR@2004-01-02 | AEHR | 0.128% | 5.9% | 501 |
| RETA@2016-05-26 |  | -0.118% | -5.4% | 439 |
| TMDX@2019-05-02 | TMDX | -0.114% | -5.3% | 501 |
| RXDX@2021-03-12 |  | -0.113% | -5.2% | 187 |
| UPST@2020-12-16 | UPST | -0.113% | -5.2% | 466 |
| MNDL@2013-06-12 | APPS | -0.105% | -4.9% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00096 | 268.1% | -0.2571% | -6.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00083 | 259.7% | -0.2168% | -5.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00100 | 165.7% | -0.1651% | -3.8% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00164 | 81.8% | -0.1343% | -3.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00141 | 87.5% | 0.1230% | 2.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00059 | 198.9% | -0.1169% | -2.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00089 | 124.8% | 0.1107% | 2.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00157 | 67.7% | 0.1060% | 2.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00076 | 135.8% | -0.1028% | -2.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00147 | -67.2% | 0.0990% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.54 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **6,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
