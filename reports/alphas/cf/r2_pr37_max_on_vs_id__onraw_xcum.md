# r2_pr37_max_on_vs_id__onraw_xcum

Minus overnight MAX ⟂ the 21-session overnight and intraday returns.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.14 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / -121% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.84 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.71% / 0.39% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.13 | -0.04 |
| residual Sharpe after momentum and reversal | -0.14 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.06 |
| rank IC x 100 | -0.05 | -0.09 |
| IC t-stat | -0.27 | -0.36 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.07 |
| Sharpe, gross, best-net half-life | -0.20 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.46 |
| best-net half-life | 60 | 20 |
| style R² | 0.33 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.13 | **-0.14** | 0.04 | -0.06 | 0.04 |
| unsmoothed (h0) | -0.13 | -0.14 | 0.04 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.35 | -0.16 | 0.05 | 0.05 | 0.13 | 0.26 | 0.04 | 0.08 | -0.13 | 0.06 | -0.14 | -0.30 | -0.11 | -0.21 | -0.00 | 0.33 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | -0.13 | -3.21% | 2.73% | 21.7% |
| 2 | -1.14 | -0.16 | -2.05% | 1.52% | 12.1% |
| 5 | -1.01 | -0.23 | -1.87% | 1.19% | 9.4% |
| 10 | -0.88 | -0.22 | -1.65% | 0.99% | 7.9% |
| 20 | -0.70 | -0.13 | -1.32% | 0.82% | 6.5% |
| 40 | -0.64 | -0.16 | -1.24% | 0.67% | 5.3% |
| 60 | -0.63 | -0.20 | -1.25% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.10 | -0.10 | -0.11 | -0.17 | -0.19 | -0.19 | -0.17 | -0.16 | -0.19 | -0.17 | -0.20 | -0.19 | -0.28 | -0.25 | -0.24 | -0.17 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.20 | -0.34 | -1.95 | -0.34 | -1.95 | -0.34 | -0.75 |
| 2023 | 0.10 | 0.13 | -1.74 | 0.13 | -1.74 | -0.04 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.13

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: -121%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.18% against -0.23%).
- Against the market: long side -0.25% a year (Sharpe -0.23), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 119%. Raw: long 0.66%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | -0.26% | -0.24 | 0.34 |
| mid | -86% | 0.19% | 0.21 | 0.33 |
| high | 73% | -0.16% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.190% | -84.1% | 481 |
| MSTR@2004-01-02 | MSTR | -0.110% | 48.7% | 501 |
| AFRM@2021-01-13 | AFRM | 0.104% | -46.1% | 500 |
| SI@2019-11-07 | SI | 0.101% | -44.5% | 314 |
| MARA@2014-07-28 | MARA | -0.093% | 41.2% | 481 |
| SNAP@2017-03-02 | SNAP | -0.088% | 38.7% | 501 |
| APP@2021-04-15 | APP | 0.085% | -37.7% | 438 |
| IOT@2021-12-15 | IOT | 0.085% | -37.5% | 249 |
| CDNA@2014-07-17 | CDNA | 0.083% | -36.9% | 501 |
| TXG@2019-09-12 | TXG | -0.083% | 36.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00084 | 268.1% | -0.2255% | 50.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00104 | 165.7% | 0.1716% | -38.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00042 | 259.7% | -0.1087% | 24.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00115 | -83.1% | 0.0954% | -21.2% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00109 | 82.8% | -0.0901% | 20.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00045 | 198.9% | -0.0894% | 19.9% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00096 | 87.8% | -0.0845% | 18.8% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00120 | 69.4% | -0.0835% | 18.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00075 | 109.2% | 0.0823% | -18.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00099 | 82.5% | -0.0819% | 18.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.03 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **3,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
