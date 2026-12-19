# r2_an34_pt_against_price__up_h63

As up (raise-after-fall leg, ungated z), DECAY 63.

Family AN, catalogue idea AN34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 24% / -2% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.25% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.41 |
| residual Sharpe after momentum and reversal | 0.87 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.41 |
| rank IC x 100 | 0.58 | 0.28 |
| IC t-stat | 1.30 | 1.05 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.60 |
| Sharpe, gross, best-net half-life | 0.90 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.10 |
| best-net half-life | 0 | 20 |
| style R² | 0.10 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.87** | 0.11 | 0.00 | 0.07 |
| unsmoothed (h0) | 0.90 | 0.87 | 0.11 | 0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.02 | 0.05 | 0.05 | -0.02 | 0.25 | -0.04 | -0.05 | 0.13 | -0.08 | -0.03 | -0.07 | -0.01 | 0.05 | 0.10 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.90 | 0.94% | 0.79% | 6.3% |
| 2 | 0.37 | 0.78 | 0.81% | 0.63% | 5.0% |
| 5 | 0.29 | 0.67 | 0.61% | 0.57% | 4.5% |
| 10 | 0.28 | 0.65 | 0.58% | 0.52% | 4.1% |
| 20 | 0.30 | 0.66 | 0.61% | 0.46% | 3.7% |
| 40 | 0.21 | 0.55 | 0.40% | 0.41% | 3.3% |
| 60 | 0.10 | 0.44 | 0.19% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.57 | 0.58 | 0.57 | 0.52 | 0.53 | 0.60 | 0.55 | 0.51 | 0.54 | 0.50 | 0.49 | 0.50 | 0.45 | 0.46 | 0.44 | 0.45 | 0.38 | 0.43 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.33 | 2.13 | 1.69 | 2.13 | 1.69 | 2.13 | 1.69 |
| 2023 | -0.17 | -0.50 | -1.01 | -0.50 | -1.01 | -0.50 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 78% of the gross P&L (24% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.94% against 1.99%).
- Against the market: long side 2.25% a year (Sharpe 0.75), short side -0.28% (Sharpe -0.12; positive = its names lagged the market); long share 114%. Raw: long 3.16%, short -1.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.73% | -0.57 | 0.21 |
| mid | 104% | 2.07% | 1.51 | 0.33 |
| high | 32% | 0.64% | 0.37 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.307% | 15.5% | 501 |
| SPWRA@2008-09-30 | SPWR | -0.262% | -13.2% | 461 |
| VTYX@2021-10-21 | VTYX | -0.253% | -12.8% | 230 |
| RTRX@2014-01-10 | TVTX | -0.247% | -12.4% | 501 |
| PTEN@2004-01-02 | PTEN | 0.224% | 11.3% | 501 |
| MARA@2014-07-28 | MARA | -0.216% | -10.9% | 481 |
| OPHT@2013-09-25 |  | 0.215% | 10.8% | 375 |
| UPST@2020-12-16 | UPST | 0.207% | 10.5% | 501 |
| CUTR@2004-03-31 | CUTR | -0.205% | -10.3% | 461 |
| MRTX@2013-07-15 | MRTX | 0.200% | 10.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00784 | 66.3% | 0.5197% | 13.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00551 | 92.9% | 0.5115% | 13.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00370 | 81.7% | 0.3021% | 7.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00346 | -80.6% | -0.2788% | -7.1% | yes |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00558 | -42.7% | -0.2384% | -6.0% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | 0.00420 | 54.3% | 0.2280% | 5.8% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | 0.00679 | -28.1% | -0.1908% | -4.8% |  |
| 2023-09-21 | RTRX@2014-01-10 | TVTX | 0.00464 | -40.7% | -0.1889% | -4.8% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.00767 | 24.6% | 0.1886% | 4.8% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.00557 | 33.8% | 0.1885% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 1.13 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **7,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
