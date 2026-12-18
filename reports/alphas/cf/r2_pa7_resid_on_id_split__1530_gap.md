# r2_pa7_resid_on_id_split__1530_gap

Intraday leg to 15:30 of t minus 0.5 x the overnight residual of t (today's gap) over its sd.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 10% / -0% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.88 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 1.20% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.85 |
| residual Sharpe after momentum and reversal | 0.90 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.78 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 0.54 | 0.68 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.22 |
| Sharpe, gross, best-net half-life | 0.44 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.90** | -0.02 | 0.49 | 0.57 |
| unsmoothed (h0) | 0.72 | 0.90 | -0.02 | 0.49 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.48 | 0.41 | -0.09 | -0.02 | -0.02 | 0.36 | -0.67 | -0.30 | -0.03 | -0.41 | 0.17 | 0.18 | 0.00 | 0.10 | -0.05 | 0.69 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 0.72 | -7.74% | 9.42% | 74.7% |
| 2 | -1.02 | 0.59 | -3.15% | 4.69% | 37.2% |
| 5 | -0.71 | 0.35 | -2.35% | 3.24% | 25.7% |
| 10 | -0.50 | 0.26 | -1.74% | 2.40% | 19.0% |
| 20 | -0.22 | 0.32 | -0.82% | 1.78% | 14.1% |
| 40 | 0.01 | 0.41 | 0.05% | 1.36% | 10.8% |
| 60 | 0.10 | 0.44 | 0.41% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.27 | -0.18 | -0.32 | -0.26 | -0.15 | -0.03 | -0.30 | -0.35 | -0.36 | -0.16 | -0.11 | -0.03 | -0.03 | -0.21 | -0.32 | -0.25 | -0.27 | -0.28 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.16 | 0.71 | -2.41 | 0.71 | -2.41 | 0.26 | -0.06 |
| 2023 | 0.13 | 0.75 | -3.66 | 0.75 | -3.66 | 0.67 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 18% of the gross P&L (10% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.74% against 1.93%).
- Against the market: long side 1.21% a year (Sharpe 0.77), short side 0.72% (Sharpe 0.54; positive = its names lagged the market); long share 63%. Raw: long 2.14%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.49% | -0.42 | 0.32 |
| mid | 85% | 1.64% | 1.37 | 0.34 |
| high | 41% | 0.78% | 0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.147% | 7.6% | 407 |
| MARA@2014-07-28 | MARA | -0.118% | -6.1% | 437 |
| MRTX@2013-07-15 | MRTX | -0.111% | -5.8% | 455 |
| PTIE@2004-01-02 | SAVA | -0.105% | -5.4% | 497 |
| RNG@2013-09-27 | RNG | 0.092% | 4.8% | 501 |
| SNTA@2007-02-06 | MDGL | 0.087% | 4.5% | 501 |
| BLI@2004-01-02 | BIG | 0.084% | 4.4% | 461 |
| YNDX@2011-05-24 |  | -0.081% | -4.2% | 39 |
| FVRR@2019-06-13 | FVRR | 0.078% | 4.1% | 501 |
| HYFM@2020-12-10 | HYFM | -0.078% | -4.0% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00072 | 268.1% | 0.1925% | 5.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00089 | 198.9% | 0.1767% | 4.6% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00152 | -61.8% | -0.0940% | -2.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00114 | 81.7% | 0.0927% | 2.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00160 | -55.0% | -0.0882% | -2.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00090 | 97.0% | 0.0878% | 2.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00097 | 82.5% | -0.0800% | -2.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00030 | 259.7% | 0.0790% | 2.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00063 | 124.8% | 0.0783% | 2.0% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00119 | 60.9% | 0.0725% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | 0.46 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **1,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
