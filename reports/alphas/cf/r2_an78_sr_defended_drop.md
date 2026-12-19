# r2_an78_sr_defended_drop

Analysts defend a stock after a sharp fall (Benzinga analyst items): shock day d with z[d] = ar[d] / sigma[d] <= -3; per distinct broker with an item on the company known in d .. d+2, D = a downgrade, a target cut of 15%+ or a cut of unknown size, F = an upgrade or a maintained / no-action item with the target held or raised; def = (F - D) / (F + D + 1), DECAY(def, d+3, 21) on the shocked line; gated z.

Family AN, catalogue idea AN78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.23 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 230% / 23% / 203% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.39 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | 0.39 |
| residual Sharpe after momentum and reversal | 0.07 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | 0.44 |
| rank IC x 100 | 0.18 | 0.29 |
| IC t-stat | 1.59 | 2.27 |
| P&L t-stat, gross, unsmoothed | -0.38 | 0.50 |
| Sharpe, gross, best-net half-life | 0.17 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.07** | 0.24 | 0.06 | 0.14 |
| unsmoothed (h0) | -0.28 | -0.29 | 0.16 | -0.20 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | 0.24 | 0.03 | -0.05 | -0.04 | 0.36 | -0.02 | 0.04 | -0.02 | -0.19 | -0.20 | -0.16 | -0.15 | 0.16 | 0.24 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.28 | -6.10% | 3.92% | 31.1% |
| 2 | -0.56 | -0.13 | -3.36% | 2.35% | 18.6% |
| 5 | -0.34 | 0.03 | -1.70% | 1.59% | 12.6% |
| 10 | -0.49 | -0.16 | -2.00% | 1.08% | 8.6% |
| 20 | -0.61 | -0.32 | -2.11% | 0.75% | 6.0% |
| 40 | -0.58 | -0.31 | -1.73% | 0.56% | 4.5% |
| 60 | -0.06 | 0.17 | -0.19% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.12 | 0.07 | 0.10 | 0.07 | 0.09 | 0.07 | 0.14 | 0.13 | 0.01 | 0.05 | 0.12 | 0.19 | 0.12 | 0.08 | -0.03 | 0.02 | 0.08 | 0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 0.08 | -0.19 | 1.06 | 0.47 | 0.08 | -0.19 |
| 2023 | 0.09 | 0.24 | 0.05 | -1.89 | -2.55 | 0.24 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 230% of the gross P&L (23% of the absolute contributions); top 10 names: 203%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.61% against 0.56%).
- Against the market: long side 1.08% a year (Sharpe 0.33), short side -0.50% (Sharpe -0.20; positive = its names lagged the market); long share 187%. Raw: long 1.98%, short -1.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 278% | 1.55% | 0.65 | 0.28 |
| mid | -149% | -0.83% | -0.46 | 0.33 |
| high | -29% | -0.16% | -0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 1.334% | 239.0% | 197 |
| WAL@2005-06-30 | WAL | 0.329% | 59.0% | 501 |
| CRNCV@2019-09-16 | CRNC | -0.278% | -49.7% | 501 |
| HMST@2012-02-10 | HMST | -0.259% | -46.4% | 188 |
| TCMD@2016-07-28 | TCMD | -0.241% | -43.2% | 189 |
| POSH@2021-01-14 |  | 0.240% | 43.0% | 115 |
| CABA@2019-10-25 | CABA | 0.215% | 38.6% | 19 |
| VTYX@2021-10-21 | VTYX | -0.210% | -37.7% | 34 |
| SFIX@2017-11-17 | SFIX | 0.209% | 37.5% | 169 |
| BTAI@2018-03-08 | BTAI | -0.209% | -37.5% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.01825 | 135.8% | 2.4778% | 223.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00719 | 81.7% | 0.5875% | 52.9% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00738 | -50.6% | -0.3737% | -33.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00136 | 268.1% | 0.3658% | 33.0% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00692 | 49.2% | 0.3408% | 30.7% |  |
| 2022-03-02 | KPTI@2013-11-06 | KPTI | 0.00823 | -39.7% | -0.3272% | -29.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00296 | 109.2% | 0.3231% | 29.1% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00365 | -80.6% | -0.2945% | -26.5% | yes |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.00714 | -38.5% | -0.2746% | -24.7% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00427 | -63.8% | -0.2723% | -24.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 180% of the gross P&L (17% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.52% against -1.93%).
- Against the market: long side -0.68% a year (Sharpe -0.11), short side -1.29% (Sharpe -0.23; positive = its names lagged the market); long share 34%. Raw: long 0.25%, short -2.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | 1.32% | 0.30 | 0.27 |
| mid | 253% | -4.89% | -1.05 | 0.32 |
| high | -85% | 1.64% | 0.40 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 1.864% | -96.6% | 63 |
| PTIE@2004-01-02 | SAVA | -1.263% | 65.5% | 63 |
| BBIO@2019-06-27 | BBIO | 1.080% | -56.0% | 20 |
| PTEN@2004-01-02 | PTEN | 1.069% | -55.4% | 60 |
| MTDR@2012-02-02 | MTDR | -1.022% | 53.0% | 42 |
| LBIO@2015-02-26 | IOVA | -0.934% | 48.4% | 30 |
| AVAN@2008-04-07 | CLDX | 0.905% | -46.9% | 21 |
| CUTR@2004-03-31 | CUTR | -0.905% | 46.9% | 63 |
| FATE@2013-10-01 | FATE | 0.869% | -45.1% | 38 |
| AA@2016-11-01 | AA | -0.797% | 41.3% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-23 | NVAX@2004-01-02 | NVAX | 0.11632 | 13.9% | 1.6190% | -42.2% |  |
| 2022-04-18 | NKTR@2004-01-02 | NKTR | 0.06335 | -23.1% | -1.4605% | 38.1% |  |
| 2022-06-22 | NVAX@2004-01-02 | NVAX | 0.13967 | 9.9% | 1.3876% | -36.2% |  |
| 2022-02-22 | KPTI@2013-11-06 | KPTI | 0.04622 | -28.4% | -1.3145% | 34.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.01990 | -61.5% | 1.2228% | -31.9% |  |
| 2022-09-21 | AA@2016-11-01 | AA | 0.11760 | -9.5% | -1.1131% | 29.0% |  |
| 2022-04-19 | PTIE@2004-01-02 | SAVA | 0.09533 | -11.3% | -1.0735% | 28.0% |  |
| 2022-07-01 | HLS@2006-10-26 | EHC | 0.06153 | -17.0% | -1.0440% | 27.2% |  |
| 2022-07-15 | AVAN@2008-04-07 | CLDX | 0.10360 | 9.8% | 1.0201% | -26.6% |  |
| 2022-02-18 | KPTI@2013-11-06 | KPTI | 0.05110 | 19.8% | 1.0136% | -26.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.01 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **7,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
