# r2_fc3_fund_breadth__blend5_vs

__blend5 sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 9% / 6% |
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 2.54 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 3.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.68% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.87 |
| residual Sharpe after momentum and reversal | 1.32 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.89 |
| rank IC x 100 | 0.85 | 0.95 |
| IC t-stat | 3.79 | 3.86 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.35 |
| Sharpe, gross, best-net half-life | 1.00 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.56 |
| best-net half-life | 0 | 40 |
| style R² | 0.64 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **1.32** | 0.31 | -0.02 | 0.60 |
| unsmoothed (h0) | 1.00 | 1.32 | 0.31 | -0.02 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.31 | -0.30 | 0.02 | 0.02 | -0.03 | -0.31 | 0.70 | 0.07 | -0.13 | 0.36 | -0.12 | -0.02 | 0.11 | 0.08 | 0.23 | 0.64 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 1.00 | 1.22% | 0.61% | 4.8% |
| 2 | 0.54 | 0.92 | 1.12% | 0.52% | 4.1% |
| 5 | 0.56 | 0.92 | 1.17% | 0.49% | 3.9% |
| 10 | 0.56 | 0.90 | 1.17% | 0.46% | 3.7% |
| 20 | 0.54 | 0.85 | 1.16% | 0.43% | 3.4% |
| 40 | 0.56 | 0.85 | 1.26% | 0.40% | 3.2% |
| 60 | 0.53 | 0.80 | 1.23% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.80 | 0.78 | 0.80 | 0.80 | 0.80 | 0.80 | 0.77 | 0.76 | 0.75 | 0.76 | 0.77 | 0.77 | 0.78 | 0.77 | 0.75 | 0.71 | 0.72 | 0.73 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.00 | 1.57 | 1.18 | 1.57 | 1.18 | 1.57 | 1.18 |
| 2023 | 0.70 | 0.33 | -0.11 | 0.33 | -0.11 | 0.33 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: -44% of the gross P&L (9% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.07% against 2.07%).
- Against the market: long side 1.36% a year (Sharpe 0.64), short side 0.68% (Sharpe 0.45; positive = its names lagged the market); long share 67%. Raw: long 2.28%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.06% | 1.33 | 0.31 |
| mid | 18% | 0.38% | 0.46 | 0.32 |
| high | 31% | 0.64% | 0.63 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.097% | -4.7% | 501 |
| ELF@2016-09-22 | ELF | 0.092% | 4.4% | 501 |
| RXDX@2021-03-12 |  | -0.071% | -3.4% | 187 |
| ROG@2004-01-02 | ROG | 0.070% | 3.4% | 501 |
| JRVR@2014-12-12 | JRVR | 0.064% | 3.1% | 501 |
| CVNA@2017-04-28 | CVNA | 0.064% | 3.1% | 481 |
| PRVB@2018-07-24 |  | 0.062% | 3.0% | 81 |
| RJF@2004-01-02 | RJF | 0.062% | 3.0% | 501 |
| SILK@2019-04-04 | SILK | -0.060% | -2.9% | 501 |
| PFSI@2013-05-09 | PFSI | -0.060% | -2.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1485% | -3.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00053 | 259.7% | 0.1389% | 3.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00052 | 198.9% | 0.1041% | 2.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00059 | 165.7% | -0.0979% | -2.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00088 | 87.5% | -0.0767% | -1.9% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00173 | -44.3% | 0.0766% | 1.9% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00104 | 67.7% | 0.0705% | 1.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00096 | 68.4% | 0.0660% | 1.6% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | 0.00142 | -45.0% | -0.0637% | -1.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00076 | 82.8% | 0.0628% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.74 | 1.11 |

## Trials

Trials in this window, every evaluation counted: **1,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
