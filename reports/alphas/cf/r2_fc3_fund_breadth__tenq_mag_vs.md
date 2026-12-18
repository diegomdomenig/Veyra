# r2_fc3_fund_breadth__tenq_mag_vs

__tenq_mag sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.80 / 1.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.32 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 9% / 21% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 2.41 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.93 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.52 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 1.31 |
| residual Sharpe after momentum and reversal | 1.80 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.24 |
| rank IC x 100 | 0.74 | 0.71 |
| IC t-stat | 3.48 | 3.26 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.92 |
| Sharpe, gross, best-net half-life | 1.38 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 | 0.85 |
| best-net half-life | 0 | 0 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.38 | **1.80** | 0.27 | -0.03 | 0.53 |
| unsmoothed (h0) | 1.38 | 1.80 | 0.27 | -0.03 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.34 | -0.27 | 0.09 | 0.04 | -0.03 | -0.26 | 0.65 | 0.11 | -0.23 | 0.32 | -0.17 | -0.09 | 0.01 | 0.03 | 0.23 | 0.62 | 1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.93 | 1.38 | 1.78% | 0.60% | 4.8% |
| 2 | 0.84 | 1.24 | 1.60% | 0.52% | 4.1% |
| 5 | 0.80 | 1.18 | 1.53% | 0.48% | 3.8% |
| 10 | 0.77 | 1.14 | 1.49% | 0.46% | 3.6% |
| 20 | 0.71 | 1.05 | 1.40% | 0.43% | 3.4% |
| 40 | 0.69 | 1.00 | 1.41% | 0.40% | 3.1% |
| 60 | 0.68 | 0.98 | 1.42% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.67 | 0.65 | 0.67 | 0.67 | 0.66 | 0.66 | 0.65 | 0.62 | 0.61 | 0.61 | 0.61 | 0.60 | 0.60 | 0.60 | 0.57 | 0.53 | 0.54 | 0.54 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.98 | 2.00 | 1.57 | 2.00 | 1.57 | 2.00 | 1.57 |
| 2023 | 0.50 | 0.66 | 0.17 | 0.66 | 0.17 | 0.66 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.38

- Top 1% of name-days: -18% of the gross P&L (9% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.47% against 2.63%).
- Against the market: long side 1.50% a year (Sharpe 0.73), short side 1.15% (Sharpe 0.73; positive = its names lagged the market); long share 57%. Raw: long 2.39%, short 0.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.34% | 1.68 | 0.31 |
| mid | 25% | 0.65% | 0.88 | 0.32 |
| high | 24% | 0.64% | 0.66 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.081% | 3.1% | 501 |
| PRVB@2018-07-24 |  | 0.076% | 2.9% | 81 |
| ROG@2004-01-02 | ROG | 0.071% | 2.7% | 501 |
| EVA@2015-04-29 | EVA | 0.068% | 2.6% | 378 |
| USNA@2004-01-02 | USNA | 0.066% | 2.5% | 501 |
| EGRX@2014-02-12 | EGRX | 0.066% | 2.5% | 501 |
| QTRX@2017-12-07 | QTRX | 0.064% | 2.4% | 501 |
| PFSI@2013-05-09 | PFSI | -0.061% | -2.3% | 501 |
| WFRD@2021-06-02 | WFRD | 0.061% | 2.3% | 397 |
| RVNC@2014-02-06 | RVNC | 0.059% | 2.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00065 | 259.7% | 0.1699% | 3.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00098 | 87.5% | -0.0861% | -1.6% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00172 | -44.3% | 0.0760% | 1.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00104 | -70.5% | 0.0733% | 1.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00101 | 67.7% | 0.0682% | 1.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00033 | 198.9% | 0.0652% | 1.2% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00090 | 69.7% | -0.0625% | -1.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00090 | 68.4% | 0.0619% | 1.2% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00107 | -56.9% | -0.0607% | -1.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00048 | 124.8% | 0.0601% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.68 | 0.96 |

## Trials

Trials in this window, every evaluation counted: **4,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
