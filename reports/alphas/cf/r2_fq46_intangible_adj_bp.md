# r2_fq46_intangible_adj_bp

Intangible-adjusted book-to-price within industry: ind((equity - goodwill + R&D capital + 0.3 x SG&A capital) / previous close market cap); capital stocks by perpetual inventory at 20% a year over at most 16 quarters; financials included.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.86 / 1.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.99 / 1.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.32 |
| Sharpe, net, traded one session later | 1.35 |
| Sharpe, net of the cost model ($100M) | 1.07 |
| annual return, net of 5 bps | 2.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / 1.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 0.96 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 1.68 | 0.96 |
| residual Sharpe after momentum and reversal | 1.86 | 1.31 |
| Sharpe, gross, returns clipped at ±30% | 1.99 | 1.07 |
| rank IC x 100 | 0.20 | -0.19 |
| IC t-stat | 1.01 | -0.70 |
| P&L t-stat, gross, unsmoothed | 2.40 | 1.65 |
| Sharpe, gross, best-net half-life | 1.64 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.35 | 0.76 |
| best-net half-life | 5 | 60 |
| style R² | 0.58 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.68 | **1.86** | -0.13 | -0.00 | 0.11 |
| unsmoothed (h0) | 1.68 | 1.86 | -0.13 | -0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.04 | -0.14 | 0.08 | 0.15 | -0.25 | 0.04 | -0.22 | -0.11 | 0.34 | 0.51 | 0.15 | 0.07 | -0.20 | 0.58 | 1.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.32 | 1.68 | 2.61% | 0.46% | 3.7% |
| 2 | 1.33 | 1.63 | 2.63% | 0.34% | 2.7% |
| 5 | 1.35 | 1.64 | 2.67% | 0.31% | 2.5% |
| 10 | 1.35 | 1.63 | 2.65% | 0.30% | 2.4% |
| 20 | 1.35 | 1.63 | 2.63% | 0.30% | 2.3% |
| 40 | 1.34 | 1.62 | 2.56% | 0.29% | 2.3% |
| 60 | 1.32 | 1.61 | 2.50% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.15 | 0.15 | 0.13 | 0.13 | 0.13 | 0.13 | 0.11 | 0.08 | 0.07 | 0.08 | 0.09 | 0.10 | 0.11 | 0.08 | 0.07 | 0.05 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.32 | 1.33 | 0.98 | 1.33 | 0.98 | 1.35 | 1.07 |
| 2023 | 0.07 | 2.10 | 1.73 | 2.10 | 1.73 | 1.99 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.68

- Top 1% of name-days: 14% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.99 (return a year 3.83% against 3.33%).
- Against the market: long side 2.35% a year (Sharpe 1.55), short side 0.97% (Sharpe 0.96; positive = its names lagged the market); long share 71%. Raw: long 3.28%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.65% | 1.55 | 0.36 |
| mid | 23% | 0.77% | 0.63 | 0.33 |
| high | 27% | 0.90% | 0.76 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.170% | -5.1% | 501 |
| CUTR@2004-03-31 | CUTR | 0.151% | 4.5% | 461 |
| BBIO@2019-06-27 | BBIO | -0.132% | -4.0% | 501 |
| TPIC@2016-07-22 | TPIC | 0.126% | 3.8% | 439 |
| TRHC@2016-09-29 | TRHC | 0.093% | 2.8% | 83 |
| DISH@2004-01-02 | DISH | -0.092% | -2.8% | 461 |
| IHRT@2019-07-18 | IHRT | 0.089% | 2.7% | 313 |
| UPLD@2014-11-06 | UPLD | 0.085% | 2.6% | 314 |
| MNDL@2013-06-12 | APPS | 0.084% | 2.5% | 461 |
| CLII@2020-11-20 | EVGO | 0.083% | 2.5% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00122 | 268.1% | -0.3280% | -5.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00173 | 81.8% | -0.1413% | -2.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00102 | 124.8% | -0.1270% | -1.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00213 | 57.7% | -0.1229% | -1.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00072 | 165.7% | -0.1200% | -1.8% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00099 | 92.9% | 0.0921% | 1.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00109 | 82.5% | -0.0896% | -1.4% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00118 | 75.9% | -0.0895% | -1.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00120 | -74.6% | 0.0893% | 1.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00085 | 93.9% | 0.0801% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.45 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **3,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
