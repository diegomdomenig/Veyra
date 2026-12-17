# r2_pm10_jump_mom__on_minus_id_rank

Overnight jump sum minus open-to-close jump sum, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -290% / 10% / 37% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.58% / 0.81% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.43 |
| residual Sharpe after momentum and reversal | 0.21 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.42 |
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 1.88 | 2.05 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.61 |
| Sharpe, gross, best-net half-life | 0.13 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.26 |
| best-net half-life | 2 | 0 |
| style R² | 0.46 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.21** | 0.19 | -0.03 | 0.38 |
| unsmoothed (h0) | 0.29 | 0.21 | 0.19 | -0.03 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.24 | -0.03 | 0.07 | -0.02 | -0.30 | 0.59 | 0.11 | -0.04 | 0.30 | -0.17 | -0.08 | 0.06 | -0.02 | 0.14 | 0.46 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.29 | -0.76% | 0.98% | 7.7% |
| 2 | -0.46 | 0.13 | -0.75% | 0.72% | 5.7% |
| 5 | -0.50 | 0.01 | -0.85% | 0.61% | 4.9% |
| 10 | -0.53 | -0.07 | -0.92% | 0.55% | 4.3% |
| 20 | -0.62 | -0.21 | -1.12% | 0.49% | 3.9% |
| 40 | -0.67 | -0.31 | -1.28% | 0.44% | 3.5% |
| 60 | -0.61 | -0.27 | -1.19% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.31 | 0.31 | 0.32 | 0.31 | 0.30 | 0.28 | 0.28 | 0.29 | 0.30 | 0.31 | 0.32 | 0.28 | 0.29 | 0.27 | 0.30 | 0.31 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.40 | 0.33 | -0.36 | 0.33 | -0.36 | 0.15 | -0.38 |
| 2023 | 0.25 | 0.24 | -0.61 | 0.24 | -0.61 | 0.10 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: -290% of the gross P&L (10% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.44% against 0.47%).
- Against the market: long side -0.30% a year (Sharpe -0.34), short side 0.78% (Sharpe 0.73; positive = its names lagged the market); long share -62%. Raw: long 0.53%, short -0.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.43% | 0.55 | 0.33 |
| mid | 86% | 0.40% | 0.49 | 0.33 |
| high | -78% | -0.37% | -0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.107% | 22.9% | 333 |
| PTIE@2004-01-02 | SAVA | -0.097% | -20.7% | 501 |
| SI@2019-11-07 | SI | 0.089% | 19.0% | 314 |
| ALGN@2004-01-02 | ALGN | -0.087% | -18.5% | 501 |
| EVA@2015-04-29 | EVA | -0.086% | -18.4% | 378 |
| NET@2019-09-13 | NET | -0.086% | -18.2% | 501 |
| ZNTL@2020-04-03 | ZNTL | 0.085% | 18.1% | 480 |
| RDFN@2017-07-28 | RDFN | 0.084% | 17.8% | 420 |
| VRX@2004-01-02 | BHC | 0.081% | 17.3% | 478 |
| VTYX@2021-10-21 | VTYX | 0.081% | 17.2% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00086 | 165.7% | -0.1427% | -15.3% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00107 | 95.5% | 0.1021% | 10.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00095 | -80.6% | 0.0770% | 8.2% | yes |
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00093 | 81.7% | -0.0758% | -8.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00073 | 99.7% | 0.0731% | 7.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00082 | -83.1% | -0.0683% | -7.3% | yes |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00099 | 68.5% | 0.0678% | 7.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00058 | 109.2% | 0.0637% | 6.8% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00118 | 52.2% | -0.0618% | -6.6% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00125 | 49.2% | -0.0614% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.67 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
