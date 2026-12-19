# r2_fq88_qmj_legs__prof_vs

Control: PROF leg sized by inverse volatility.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 9% / 13% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 2.14 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.50 |
| residual Sharpe after momentum and reversal | 0.66 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.59 |
| rank IC x 100 | 0.81 | 1.57 |
| IC t-stat | 2.85 | 3.24 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.77 |
| Sharpe, gross, best-net half-life | 0.69 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.61 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.66** | 0.10 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.69 | 0.66 | 0.10 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | -0.34 | 0.06 | -0.06 | -0.14 | 0.17 | 0.04 | 0.23 | 0.10 | -0.00 | -0.18 | 0.63 | 0.00 | 0.03 | 0.61 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.69 | 0.99% | 0.40% | 3.2% |
| 2 | 0.37 | 0.63 | 0.88% | 0.36% | 2.9% |
| 5 | 0.36 | 0.61 | 0.84% | 0.35% | 2.8% |
| 10 | 0.35 | 0.60 | 0.82% | 0.34% | 2.7% |
| 20 | 0.34 | 0.59 | 0.81% | 0.34% | 2.7% |
| 40 | 0.34 | 0.58 | 0.80% | 0.33% | 2.6% |
| 60 | 0.33 | 0.57 | 0.77% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.79 | 0.80 | 0.79 | 0.82 | 0.81 | 0.82 | 0.81 | 0.79 | 0.81 | 0.81 | 0.79 | 0.82 | 0.82 | 0.79 | 0.81 | 0.79 | 0.78 | 0.79 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.57 | 0.18 | -0.07 | 0.18 | -0.07 | 0.18 | -0.07 |
| 2023 | 1.06 | 1.36 | 1.05 | 1.36 | 1.05 | 1.36 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -69% of the gross P&L (9% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.89% against 1.64%).
- Against the market: long side 1.09% a year (Sharpe 0.51), short side 0.50% (Sharpe 0.31; positive = its names lagged the market); long share 69%. Raw: long 2.00%, short -0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.65% | 0.62 | 0.30 |
| mid | -7% | -0.11% | -0.09 | 0.33 |
| high | 67% | 1.10% | 1.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.124% | 7.6% | 378 |
| PRAA@2004-01-02 | PRAA | 0.100% | 6.1% | 482 |
| RXDX@2021-03-12 |  | -0.089% | -5.4% | 187 |
| ELF@2016-09-22 | ELF | 0.088% | 5.4% | 501 |
| MRVI@2020-11-20 | MRVI | -0.086% | -5.2% | 460 |
| MED@2004-01-02 | MED | -0.079% | -4.8% | 501 |
| FIC@2004-01-02 | FICO | 0.075% | 4.6% | 501 |
| BCC@2013-02-06 | BCC | 0.074% | 4.5% | 501 |
| LPG@2014-05-08 | LPG | 0.074% | 4.5% | 501 |
| SMTC@2004-01-02 | SMTC | -0.070% | -4.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00049 | 268.1% | -0.1306% | -4.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00075 | 165.7% | -0.1241% | -3.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00046 | 259.7% | -0.1189% | -3.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00116 | 79.2% | 0.0921% | 2.8% |  |
| 2023-08-02 | DRVN@2021-01-15 | DRVN | -0.00204 | -41.2% | 0.0840% | 2.6% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00186 | -44.3% | 0.0823% | 2.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00115 | -67.2% | 0.0773% | 2.4% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | -0.00241 | -30.4% | 0.0733% | 2.3% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00105 | 69.7% | -0.0730% | -2.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00051 | 135.8% | -0.0696% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.79 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **6,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
