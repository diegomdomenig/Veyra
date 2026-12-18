# r2_pm64_dividend_month_premium__hiyld_yld

Top-third yield payers, scaled by the yield (+Y in the window, payers balance).

Family PM, catalogue idea PM64; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.75 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.49 / -0.77 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.41 / -0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 19% / -96% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0061 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -1.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.51 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.75 | -0.84 |
| residual Sharpe after momentum and reversal | -0.49 | -0.72 |
| Sharpe, gross, returns clipped at ±30% | -0.41 | -0.54 |
| rank IC x 100 | 0.24 | -0.09 |
| IC t-stat | 0.98 | -0.48 |
| P&L t-stat, gross, unsmoothed | -1.18 | -1.26 |
| Sharpe, gross, best-net half-life | -0.43 | -0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.41 | **-0.49** | 0.09 | 0.02 | 0.07 |
| unsmoothed (h0) | -0.75 | -0.77 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.00 | 0.23 | 0.10 | 0.01 | -0.16 | 0.20 | 0.02 | 0.20 | -0.01 | -0.66 | -0.43 | -0.25 | -0.33 | 0.21 | 0.60 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | -0.75 | -3.06% | 1.76% | 13.9% |
| 2 | -1.92 | -0.76 | -2.74% | 1.40% | 11.1% |
| 5 | -1.92 | -0.79 | -2.70% | 1.35% | 10.7% |
| 10 | -1.83 | -0.73 | -2.59% | 1.31% | 10.4% |
| 20 | -1.46 | -0.53 | -2.24% | 1.18% | 9.4% |
| 40 | -1.10 | -0.41 | -1.91% | 0.95% | 7.6% |
| 60 | -0.99 | -0.43 | -1.85% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.39 | 0.36 | 0.37 | 0.25 | 0.21 | 0.19 | 0.15 | 0.05 | -0.02 | 0.15 | 0.06 | 0.19 | 0.30 | 0.32 | 0.35 | 0.12 | 0.01 | 0.03 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.64 | -1.04 | -1.68 | -0.30 | -1.73 | -1.08 | -1.60 |
| 2023 | -0.15 | 0.33 | -0.42 | -1.21 | -2.64 | 0.37 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.41

- Top 1% of name-days: 187% of the gross P&L (19% of the absolute contributions); top 10 names: -96%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.71% against -0.71%).
- Against the market: long side 0.76% a year (Sharpe 0.22), short side -1.45% (Sharpe -0.35; positive = its names lagged the market); long share -111%. Raw: long 1.67%, short -2.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | 0.15% | 0.14 | 0.34 |
| mid | 83% | -0.58% | -0.64 | 0.31 |
| high | 39% | -0.27% | -0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.437% | -61.9% | 378 |
| BLI@2004-01-02 | BIG | 0.220% | -31.2% | 461 |
| LNC@2004-01-02 | LNC | 0.201% | -28.4% | 501 |
| RCII@2004-01-02 | UPBD | -0.166% | 23.5% | 501 |
| HOC@2004-01-02 | DINO | -0.148% | 20.9% | 501 |
| COLB@2004-01-02 | COLB | 0.143% | -20.2% | 501 |
| IBOC@2004-01-02 | IBOC | -0.136% | 19.3% | 501 |
| CCw@2015-06-19 | CC | -0.132% | 18.8% | 501 |
| CBRL@2004-01-02 | CBRL | 0.131% | -18.6% | 501 |
| AAP@2004-01-02 | AAP | 0.131% | -18.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00186 | 87.8% | -0.1637% | 11.7% |  |
| 2023-12-15 | ZIM@2021-01-28 | ZIM | -0.00792 | 18.0% | -0.1424% | 10.2% |  |
| 2023-05-31 | AAP@2004-01-02 | AAP | -0.00404 | -35.0% | 0.1416% | -10.1% |  |
| 2022-03-08 | HOC@2004-01-02 | HFC | -0.00848 | 16.4% | -0.1388% | 9.9% |  |
| 2023-02-28 | TTEC@2004-01-02 | TTEC | -0.00807 | -15.9% | 0.1282% | -9.1% |  |
| 2023-10-10 | EVA@2015-04-29 | EVA | -0.00600 | 20.7% | -0.1240% | 8.8% |  |
| 2023-03-01 | BGS@2007-05-23 | BGS | -0.00425 | 28.5% | -0.1212% | 8.6% |  |
| 2023-10-24 | EVA@2015-04-29 | EVA | -0.00603 | 20.0% | -0.1206% | 8.6% |  |
| 2023-05-03 | RUTH@2005-08-09 | RUTH | -0.00352 | 34.0% | -0.1197% | 8.5% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.00422 | 26.8% | -0.1130% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.75

- Top 1% of name-days: -61% of the gross P&L (20% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe -0.76 (return a year -1.03% against -1.06%).
- Against the market: long side 1.54% a year (Sharpe 0.35), short side -2.62% (Sharpe -0.59; positive = its names lagged the market); long share -143%. Raw: long 2.49%, short -3.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | 0.10% | 0.10 | 0.33 |
| mid | 64% | -0.68% | -0.76 | 0.31 |
| high | 45% | -0.47% | -0.53 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPS@2004-01-02 | GPS | -0.311% | 29.4% | 501 |
| RCII@2004-01-02 | UPBD | -0.206% | 19.5% | 501 |
| TDS@2004-01-02 | TDS | -0.202% | 19.1% | 501 |
| CVBF@2004-01-02 | CVBF | -0.171% | 16.2% | 501 |
| SWBI@2020-06-01 | SWBI | -0.162% | 15.3% | 501 |
| HE@2004-01-02 | HE | -0.151% | 14.3% | 501 |
| CWH@2016-10-07 | CWH | -0.141% | 13.3% | 501 |
| FRG@2019-11-15 |  | -0.140% | 13.2% | 294 |
| BX@2007-06-22 | BX | 0.134% | -12.7% | 501 |
| C@2004-01-02 | C | 0.133% | -12.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00315 | 81.7% | 0.2571% | -12.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00321 | -67.2% | -0.2154% | 10.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00236 | 87.8% | -0.2070% | 9.9% |  |
| 2023-06-29 | GBX@2004-01-02 | GBX | 0.00522 | 31.8% | 0.1660% | -7.9% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00415 | 39.9% | 0.1656% | -7.9% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00291 | -50.6% | -0.1474% | 7.0% |  |
| 2023-04-25 | HMST@2012-02-10 | HMST | 0.00366 | -35.2% | -0.1288% | 6.1% |  |
| 2023-03-13 | CMA@2004-01-02 | CMA | 0.00459 | -27.7% | -0.1270% | 6.0% |  |
| 2022-02-28 | FTN@2004-01-02 | FHN | 0.00405 | 28.7% | 0.1162% | -5.5% |  |
| 2023-09-20 | SCS@2004-01-02 | SCS | 0.00587 | 19.3% | 0.1133% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.47 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **4,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
