# r2_fq2_cbop_true__cfo_vs

__ctrl_cfo sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -174% / 9% / -23% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.45 |
| residual Sharpe after momentum and reversal | 0.41 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.58 |
| rank IC x 100 | 0.71 | 1.21 |
| IC t-stat | 2.33 | 3.16 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.65 |
| Sharpe, gross, best-net half-life | 0.47 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.54 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.41** | 0.12 | 0.02 | 0.06 |
| unsmoothed (h0) | 0.47 | 0.41 | 0.12 | 0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.14 | 0.17 | -0.04 | -0.12 | 0.20 | 0.04 | 0.23 | 0.02 | -0.19 | -0.34 | 0.44 | -0.22 | 0.13 | 0.54 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.47 | 0.46% | 0.42% | 3.3% |
| 2 | 0.13 | 0.39 | 0.32% | 0.38% | 3.0% |
| 5 | 0.10 | 0.36 | 0.25% | 0.37% | 2.9% |
| 10 | 0.08 | 0.33 | 0.19% | 0.36% | 2.9% |
| 20 | 0.05 | 0.30 | 0.12% | 0.35% | 2.8% |
| 40 | 0.03 | 0.27 | 0.06% | 0.35% | 2.8% |
| 60 | 0.03 | 0.27 | 0.06% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.70 | 0.72 | 0.69 | 0.72 | 0.70 | 0.70 | 0.71 | 0.71 | 0.72 | 0.72 | 0.69 | 0.71 | 0.71 | 0.68 | 0.70 | 0.69 | 0.68 | 0.67 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.37 | -0.34 | -0.61 | -0.34 | -0.61 | -0.34 | -0.61 |
| 2023 | 1.04 | 1.40 | 1.12 | 1.40 | 1.12 | 1.40 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -174% of the gross P&L (9% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.46% against 1.13%).
- Against the market: long side 0.82% a year (Sharpe 0.43), short side 0.28% (Sharpe 0.20; positive = its names lagged the market); long share 74%. Raw: long 1.72%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.37% | 0.36 | 0.31 |
| mid | -27% | -0.30% | -0.29 | 0.33 |
| high | 94% | 1.06% | 0.95 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.131% | 11.6% | 378 |
| SNTA@2007-02-06 | MDGL | -0.106% | -9.4% | 501 |
| PRAA@2004-01-02 | PRAA | 0.102% | 9.1% | 482 |
| RXDX@2021-03-12 |  | -0.088% | -7.8% | 187 |
| RETA@2016-05-26 |  | -0.088% | -7.8% | 439 |
| BCC@2013-02-06 | BCC | 0.074% | 6.6% | 501 |
| GE@2004-01-02 | GE | -0.074% | -6.5% | 501 |
| PRVB@2018-07-24 |  | -0.071% | -6.3% | 81 |
| VNDA@2006-04-12 | VNDA | -0.070% | -6.2% | 439 |
| MRVI@2020-11-20 | MRVI | -0.069% | -6.1% | 460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00078 | 268.1% | -0.2101% | -9.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00061 | 259.7% | -0.1584% | -7.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00074 | 165.7% | -0.1233% | -5.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00104 | 87.5% | 0.0909% | 4.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00045 | 198.9% | -0.0897% | -4.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00126 | 68.4% | -0.0863% | -3.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00105 | -74.6% | 0.0781% | 3.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00115 | -67.2% | 0.0772% | 3.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00057 | 135.8% | -0.0768% | -3.4% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00169 | -44.9% | -0.0760% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.71 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
