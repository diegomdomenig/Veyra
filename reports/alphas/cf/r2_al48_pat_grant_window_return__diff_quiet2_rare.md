# r2_al48_pat_grant_window_return__diff_quiet2_rare

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.24 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.74% / 2.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.86 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.19 |
| residual Sharpe after momentum and reversal | 0.81 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.28 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 0.84 | 0.91 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.28 |
| Sharpe, gross, best-net half-life | 0.78 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.81** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.16 | 0.19 | -0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.12 | 0.01 | 0.01 | -0.02 | 0.10 | -0.10 | 0.00 | -0.04 | -0.06 | 0.10 | 0.12 | 0.08 | 0.11 | -0.02 | 0.07 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.16 | -0.81% | 0.94% | 7.5% |
| 2 | -0.26 | 0.14 | -0.61% | 0.70% | 5.5% |
| 5 | -0.20 | 0.15 | -0.47% | 0.58% | 4.6% |
| 10 | -0.09 | 0.24 | -0.21% | 0.51% | 4.0% |
| 20 | 0.13 | 0.44 | 0.30% | 0.46% | 3.6% |
| 40 | 0.41 | 0.70 | 0.94% | 0.42% | 3.3% |
| 60 | 0.49 | 0.78 | 1.11% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.13 | 0.18 | 0.18 | 0.15 | 0.10 | 0.12 | 0.10 | 0.14 | 0.10 | 0.15 | 0.13 | 0.09 | 0.08 | 0.08 | 0.10 | 0.10 | 0.09 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.07 | -0.46 | -0.76 | -1.13 | -1.65 | -0.46 | -0.76 |
| 2023 | 0.22 | 2.10 | 1.82 | 1.43 | 0.93 | 2.10 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -12% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.64% against 1.76%).
- Against the market: long side -0.74% a year (Sharpe -0.20), short side 2.52% (Sharpe 0.68; positive = its names lagged the market); long share -42%. Raw: long 0.14%, short 1.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 219% | 3.87% | 2.32 | 0.31 |
| mid | -31% | -0.55% | -0.30 | 0.36 |
| high | -88% | -1.55% | -1.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.359% | -20.4% | 210 |
| CDXS@2010-04-22 | CDXS | 0.352% | 20.0% | 252 |
| IOT@2021-12-15 | IOT | 0.291% | 16.5% | 249 |
| SNTA@2007-02-06 | MDGL | -0.283% | -16.0% | 501 |
| HAQ.U@2005-07-29 | ALT | 0.271% | 15.4% | 230 |
| QTRX@2017-12-07 | QTRX | 0.264% | 15.0% | 501 |
| PSNL@2019-06-20 | PSNL | -0.259% | -14.7% | 104 |
| NVAX@2004-01-02 | NVAX | -0.254% | -14.4% | 501 |
| RYTM@2017-10-05 | RYTM | 0.244% | 13.8% | 437 |
| TMDX@2019-05-02 | TMDX | 0.242% | 13.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00171 | 268.1% | -0.4576% | -13.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00375 | 109.2% | -0.4089% | -11.7% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00435 | 82.8% | -0.3602% | -10.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00166 | 198.9% | 0.3294% | 9.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00441 | 68.5% | 0.3021% | 8.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00322 | 87.5% | -0.2815% | -8.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00198 | 135.8% | -0.2692% | -7.7% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | -0.00491 | -54.7% | 0.2684% | 7.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00328 | 69.3% | -0.2274% | -6.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00368 | -61.5% | -0.2262% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -158% of the gross P&L (10% of the absolute contributions); top 10 names: -304%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.59% against 0.37%).
- Against the market: long side -1.17% a year (Sharpe -0.32), short side 1.59% (Sharpe 0.43; positive = its names lagged the market); long share -279%. Raw: long -0.28%, short 0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 507% | 1.90% | 1.16 | 0.31 |
| mid | 51% | 0.19% | 0.11 | 0.36 |
| high | -458% | -1.71% | -1.37 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.456% | -121.8% | 210 |
| AFRM@2021-01-13 | AFRM | 0.335% | 89.4% | 379 |
| MSTR@2004-01-02 | MSTR | 0.307% | 82.1% | 479 |
| APLS@2017-11-09 | APLS | -0.306% | -81.8% | 501 |
| TPTX@2019-04-17 |  | -0.276% | -73.8% | 168 |
| SNTA@2007-02-06 | MDGL | -0.273% | -72.8% | 501 |
| AEHR@2004-01-02 | AEHR | -0.256% | -68.4% | 501 |
| RYTM@2017-10-05 | RYTM | 0.247% | 66.0% | 356 |
| PRTA@2012-12-21 | PRTA | -0.233% | -62.3% | 501 |
| DMYI@2021-01-04 | IONQ | -0.228% | -60.9% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00262 | 198.9% | -0.5206% | -69.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00377 | 135.8% | -0.5112% | -68.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00383 | 118.4% | -0.4536% | -60.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00158 | 268.1% | -0.4233% | -56.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00434 | 87.5% | -0.3800% | -51.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00348 | 82.8% | -0.2882% | -38.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00250 | 109.2% | -0.2731% | -36.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00385 | 68.5% | 0.2639% | 35.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00350 | -70.5% | -0.2469% | -33.2% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00282 | 79.2% | 0.2235% | 30.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.31 | -0.19 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **3,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
