# r2_pa7_resid_on_id_split

Minus the 5-session sum of the intraday (open -> close) PCA residual over its sd, plus 0.5 x the same for the overnight (close -> open) residual (bars to t-1).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.69 / 1.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 10% / 6% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.47 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.40% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 1.51 |
| residual Sharpe after momentum and reversal | 1.69 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 1.42 |
| rank IC x 100 | -0.18 | -0.06 |
| IC t-stat | -0.91 | -0.28 |
| P&L t-stat, gross, unsmoothed | 1.76 | 2.36 |
| Sharpe, gross, best-net half-life | 0.16 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.69** | -0.05 | 0.36 | 0.57 |
| unsmoothed (h0) | 1.21 | 1.69 | -0.05 | 0.36 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.44 | 0.41 | 0.00 | 0.01 | -0.01 | 0.35 | -0.63 | -0.27 | 0.03 | -0.42 | 0.11 | 0.04 | -0.10 | -0.03 | 0.00 | 0.57 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | 1.21 | -5.01% | 7.21% | 57.3% |
| 2 | -1.15 | 0.77 | -2.53% | 3.98% | 31.6% |
| 5 | -1.03 | 0.29 | -2.39% | 2.81% | 22.3% |
| 10 | -0.91 | 0.05 | -2.22% | 2.09% | 16.6% |
| 20 | -0.67 | 0.03 | -1.72% | 1.54% | 12.2% |
| 40 | -0.42 | 0.11 | -1.12% | 1.15% | 9.1% |
| 60 | -0.31 | 0.16 | -0.82% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.07 | -0.15 | -0.09 | -0.15 | -0.13 | -0.26 | -0.29 | -0.28 | -0.18 | -0.13 | -0.04 | -0.02 | -0.08 | -0.19 | -0.17 | -0.10 | -0.14 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.00 | 1.29 | -1.83 | 1.29 | -1.83 | 0.10 | -0.33 |
| 2023 | -0.37 | 1.13 | -3.52 | 1.13 | -3.52 | 0.23 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 72% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.18% against 2.45%).
- Against the market: long side 1.65% a year (Sharpe 1.39), short side 0.80% (Sharpe 0.77; positive = its names lagged the market); long share 67%. Raw: long 2.59%, short -0.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.43% | 0.40 | 0.34 |
| mid | 58% | 1.41% | 1.44 | 0.33 |
| high | 25% | 0.61% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.211% | 8.6% | 407 |
| SNTA@2007-02-06 | MDGL | 0.147% | 6.0% | 501 |
| MARA@2014-07-28 | MARA | -0.129% | -5.3% | 437 |
| HYFM@2020-12-10 | HYFM | -0.084% | -3.4% | 103 |
| PAGS@2018-01-24 | PAGS | -0.083% | -3.4% | 501 |
| NOVA@2019-07-25 | NOVA | 0.081% | 3.3% | 501 |
| TTD@2016-09-21 | TTD | -0.080% | -3.3% | 501 |
| HMST@2012-02-10 | HMST | -0.080% | -3.2% | 461 |
| DNLI@2017-12-08 | DNLI | 0.079% | 3.2% | 501 |
| BLI@2004-01-02 | BIG | 0.078% | 3.2% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00093 | 268.1% | 0.2493% | 5.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00112 | 198.9% | 0.2232% | 4.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00050 | 259.7% | 0.1293% | 2.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00100 | 82.5% | -0.0825% | -1.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00083 | 97.0% | 0.0809% | 1.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00132 | 60.9% | 0.0806% | 1.7% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00088 | 82.8% | -0.0729% | -1.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00089 | 81.7% | 0.0728% | 1.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00043 | 165.7% | -0.0719% | -1.5% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00128 | 53.7% | -0.0688% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.12 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **1,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
