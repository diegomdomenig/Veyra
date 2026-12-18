# r2_fq2_cbop_true

Cash-based operating profitability: (OP - d receivables - d inventory + d payables + d deferred revenue) / assets a year earlier, changes over 4 quarters; ex-financials.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.58 |
| residual Sharpe after momentum and reversal | 0.68 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.64 |
| rank IC x 100 | 0.89 | 1.61 |
| IC t-stat | 3.12 | 3.53 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.91 |
| Sharpe, gross, best-net half-life | 0.72 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.47 |
| best-net half-life | 0 | 0 |
| style R² | 0.61 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.68** | 0.12 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.72 | 0.68 | 0.12 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | -0.32 | 0.07 | -0.13 | -0.18 | 0.20 | 0.03 | 0.23 | 0.12 | 0.04 | -0.03 | 0.68 | 0.08 | 0.01 | 0.61 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.72 | 1.41% | 0.40% | 3.2% |
| 2 | 0.47 | 0.68 | 1.36% | 0.35% | 2.8% |
| 5 | 0.47 | 0.68 | 1.36% | 0.34% | 2.7% |
| 10 | 0.43 | 0.64 | 1.24% | 0.33% | 2.6% |
| 20 | 0.37 | 0.57 | 1.06% | 0.33% | 2.6% |
| 40 | 0.27 | 0.47 | 0.77% | 0.32% | 2.6% |
| 60 | 0.20 | 0.40 | 0.58% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.86 | 0.86 | 0.84 | 0.88 | 0.87 | 0.88 | 0.87 | 0.87 | 0.88 | 0.88 | 0.87 | 0.90 | 0.90 | 0.88 | 0.89 | 0.87 | 0.86 | 0.87 | 0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.57 | 0.02 | -0.20 | 0.02 | -0.20 | 0.02 | -0.20 |
| 2023 | 1.21 | 1.53 | 1.30 | 1.53 | 1.30 | 1.53 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -65% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.29% against 2.06%).
- Against the market: long side 0.56% a year (Sharpe 0.25), short side 1.44% (Sharpe 0.56; positive = its names lagged the market); long share 28%. Raw: long 1.48%, short 0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.24% | 0.19 | 0.33 |
| mid | 10% | 0.20% | 0.15 | 0.34 |
| high | 79% | 1.62% | 1.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.322% | 15.6% | 481 |
| EVA@2015-04-29 | EVA | 0.198% | 9.6% | 378 |
| SNTA@2007-02-06 | MDGL | -0.158% | -7.7% | 501 |
| AEHR@2004-01-02 | AEHR | 0.144% | 7.0% | 501 |
| NVAX@2004-01-02 | NVAX | -0.135% | -6.5% | 501 |
| EGRX@2014-02-12 | EGRX | -0.123% | -6.0% | 501 |
| NFE@2019-01-31 | NFE | 0.120% | 5.8% | 501 |
| RXDX@2021-03-12 |  | -0.118% | -5.7% | 187 |
| MRVI@2020-11-20 | MRVI | -0.118% | -5.7% | 460 |
| CDXS@2010-04-22 | CDXS | -0.109% | -5.3% | 252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00114 | 268.1% | -0.3047% | -7.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00090 | 259.7% | -0.2343% | -5.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00102 | 165.7% | -0.1694% | -4.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00204 | 82.8% | 0.1691% | 4.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00159 | 87.5% | 0.1388% | 3.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00162 | 79.2% | 0.1287% | 3.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00178 | -67.2% | 0.1196% | 2.9% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00169 | 68.4% | -0.1154% | -2.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00138 | 82.0% | -0.1130% | -2.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00099 | 109.2% | -0.1085% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 1.02 | 1.02 |

## Trials

Trials in this window, every evaluation counted: **582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
