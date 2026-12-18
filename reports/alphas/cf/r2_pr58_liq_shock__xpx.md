# r2_pr58_liq_shock__xpx

LIQU after removing the price trend, the 21-session return and sum of |r|.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 11% / 45% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.90% / 0.64% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.17 |
| residual Sharpe after momentum and reversal | 0.27 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.24 |
| rank IC x 100 | 0.21 | 0.06 |
| IC t-stat | 1.03 | 0.31 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.27 |
| Sharpe, gross, best-net half-life | -0.18 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.27** | 0.11 | -0.09 | 0.16 |
| unsmoothed (h0) | 0.29 | 0.27 | 0.11 | -0.09 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.01 | 0.24 | 0.10 | 0.03 | 0.13 | 0.24 | 0.08 | -0.09 | 0.23 | -0.14 | -0.21 | -0.21 | -0.27 | 0.09 | 0.44 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.29 | -2.07% | 2.33% | 18.5% |
| 2 | -0.70 | 0.10 | -1.24% | 1.16% | 9.2% |
| 5 | -0.72 | -0.09 | -1.29% | 0.88% | 6.9% |
| 10 | -0.81 | -0.29 | -1.48% | 0.70% | 5.6% |
| 20 | -0.88 | -0.44 | -1.63% | 0.57% | 4.5% |
| 40 | -0.79 | -0.41 | -1.51% | 0.48% | 3.8% |
| 60 | -0.54 | -0.18 | -1.04% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.12 | 0.13 | 0.10 | 0.12 | 0.16 | 0.16 | 0.11 | 0.11 | 0.09 | 0.06 | 0.11 | 0.09 | 0.07 | 0.05 | 0.11 | 0.14 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.65 | 1.26 | -0.02 | 1.26 | -0.02 | -0.26 | -0.59 |
| 2023 | -0.23 | -1.07 | -2.81 | -1.07 | -2.81 | -0.07 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: -99% of the gross P&L (11% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.63% against 0.51%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.56% (Sharpe 0.50; positive = its names lagged the market); long share -4%. Raw: long 0.89%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 0.66% | 0.40 | 0.35 |
| mid | -185% | -0.94% | -0.95 | 0.34 |
| high | 155% | 0.79% | 0.90 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.215% | 42.1% | 501 |
| FRC@2010-12-09 |  | -0.100% | -19.6% | 333 |
| MOTV@2021-02-01 | FRGE | -0.092% | -18.1% | 64 |
| NVAX@2004-01-02 | NVAX | -0.092% | -18.0% | 501 |
| TGTX@2013-05-30 | TGTX | 0.085% | 16.6% | 416 |
| IMGN@2004-01-02 | IMGN | -0.077% | -15.1% | 210 |
| YNDX@2011-05-24 |  | 0.076% | 14.9% | 40 |
| AI@2020-12-09 | AI | 0.073% | 14.2% | 501 |
| HMST@2012-02-10 | HMST | 0.072% | 14.1% | 461 |
| RETA@2016-05-26 |  | 0.072% | 14.0% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00104 | 268.1% | 0.2780% | 27.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00103 | 198.9% | 0.2042% | 20.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00102 | 109.2% | -0.1116% | -11.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00080 | 135.8% | -0.1091% | -10.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00125 | 81.7% | 0.1022% | 10.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00117 | 81.8% | 0.0960% | 9.4% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00113 | 82.0% | 0.0923% | 9.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00134 | 66.5% | 0.0894% | 8.8% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00154 | 57.5% | 0.0885% | 8.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00131 | -67.2% | -0.0878% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | -0.23 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **2,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
