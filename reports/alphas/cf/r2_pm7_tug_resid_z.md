# r2_pm7_tug_resid_z

rk(Zi) - rk(Zo), Z = T-stat of the industry-relative intraday / overnight return over t-252..t-22 (catalogue main).

Family PM, catalogue idea PM7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.54 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 10% / 4% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.80 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.70 |
| residual Sharpe after momentum and reversal | 0.49 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.83 |
| rank IC x 100 | 0.15 | 0.43 |
| IC t-stat | 0.71 | 1.46 |
| P&L t-stat, gross, unsmoothed | 0.60 | 1.08 |
| Sharpe, gross, best-net half-life | 0.45 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.55 |
| best-net half-life | 60 | 5 |
| style R² | 0.25 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.49** | 0.08 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.44 | 0.42 | 0.08 | -0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.16 | -0.01 | 0.12 | 0.09 | -0.14 | 0.19 | 0.14 | -0.04 | 0.08 | -0.27 | -0.28 | -0.17 | -0.17 | -0.08 | 0.25 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.44 | -0.43% | 1.05% | 8.4% |
| 2 | 0.10 | 0.51 | 0.20% | 0.55% | 4.4% |
| 5 | 0.13 | 0.48 | 0.24% | 0.44% | 3.5% |
| 10 | 0.10 | 0.42 | 0.19% | 0.38% | 3.0% |
| 20 | 0.08 | 0.40 | 0.15% | 0.34% | 2.7% |
| 40 | 0.09 | 0.41 | 0.17% | 0.32% | 2.6% |
| 60 | 0.13 | 0.45 | 0.23% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.16 | 0.15 | 0.15 | 0.13 | 0.12 | 0.10 | 0.10 | 0.09 | 0.07 | 0.06 | 0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.16 | 0.17 | -0.24 | 0.04 | -0.62 | 0.18 | -0.14 |
| 2023 | 0.47 | 0.89 | 0.48 | 0.89 | 0.22 | 0.75 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 24% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.02% against 1.00%).
- Against the market: long side 0.44% a year (Sharpe 0.42), short side 0.54% (Sharpe 0.49; positive = its names lagged the market); long share 45%. Raw: long 1.37%, short -0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.28% | -0.23 | 0.35 |
| mid | 35% | 0.35% | 0.33 | 0.34 |
| high | 93% | 0.93% | 1.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VACQ@2020-11-24 | RKLB | 0.098% | 9.8% | 209 |
| NAKD@2015-12-18 | CENN | 0.092% | 9.2% | 20 |
| MARA@2014-07-28 | MARA | -0.089% | -8.9% | 481 |
| FTI@2004-01-02 | FTI | 0.086% | 8.6% | 501 |
| RETA@2016-05-26 |  | 0.080% | 8.0% | 439 |
| EHTH@2006-10-13 | EHTH | -0.080% | -8.0% | 189 |
| IMGN@2004-01-02 | IMGN | -0.080% | -8.0% | 210 |
| PSAC@2020-09-02 | FFIE | 0.079% | 7.9% | 20 |
| HAQ.U@2005-07-29 | ALT | -0.077% | -7.7% | 230 |
| PRVB@2018-07-24 |  | -0.073% | -7.3% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00064 | 259.7% | -0.1652% | -8.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00082 | 198.9% | 0.1629% | 8.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00099 | 124.8% | 0.1233% | 6.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00128 | -83.1% | -0.1064% | -5.4% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00094 | 99.7% | -0.0935% | -4.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00066 | 135.8% | -0.0899% | -4.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00031 | 268.1% | -0.0824% | -4.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00147 | 52.6% | 0.0773% | 3.9% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00145 | 49.4% | -0.0717% | -3.6% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00127 | -54.7% | -0.0693% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 20% of the gross P&L (10% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.88% against 0.87%).
- Against the market: long side 0.32% a year (Sharpe 0.31), short side 0.53% (Sharpe 0.48; positive = its names lagged the market); long share 38%. Raw: long 1.25%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.23% | -0.20 | 0.35 |
| mid | 32% | 0.28% | 0.27 | 0.34 |
| high | 95% | 0.83% | 0.91 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VACQ@2020-11-24 | RKLB | 0.099% | 11.4% | 209 |
| NAKD@2015-12-18 | CENN | 0.093% | 10.6% | 20 |
| MARA@2014-07-28 | MARA | -0.090% | -10.3% | 481 |
| FTI@2004-01-02 | FTI | 0.087% | 9.9% | 501 |
| EHTH@2006-10-13 | EHTH | -0.083% | -9.5% | 189 |
| RETA@2016-05-26 |  | 0.082% | 9.3% | 439 |
| PSAC@2020-09-02 | FFIE | 0.079% | 9.0% | 20 |
| HAQ.U@2005-07-29 | ALT | -0.075% | -8.6% | 230 |
| IMGN@2004-01-02 | IMGN | -0.074% | -8.5% | 210 |
| PRVB@2018-07-24 |  | -0.071% | -8.1% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00085 | 198.9% | 0.1695% | 9.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00062 | 259.7% | -0.1601% | -9.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00097 | 124.8% | 0.1210% | 7.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00127 | -83.1% | -0.1057% | -6.1% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00093 | 99.7% | -0.0922% | -5.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00066 | 135.8% | -0.0892% | -5.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00142 | 52.6% | 0.0749% | 4.3% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00145 | 49.4% | -0.0716% | -4.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00025 | 268.1% | -0.0678% | -3.9% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00124 | -54.7% | -0.0676% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.01 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **1,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
