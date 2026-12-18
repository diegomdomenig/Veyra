# r2_al48_pat_grant_window_return__diff_quiet2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against the company's quiet non-grant Tuesdays over 26 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p).

Family AL, catalogue idea AL48; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.13 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 12% / 64% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 1.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.41 |
| residual Sharpe after momentum and reversal | 0.73 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 1.10 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 1.62 | 1.71 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.67 |
| Sharpe, gross, best-net half-life | 0.69 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.73** | -0.05 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.39 | -0.06 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.16 | 0.02 | 0.01 | 0.03 | 0.11 | -0.15 | -0.02 | -0.01 | -0.10 | 0.03 | 0.05 | -0.02 | 0.04 | -0.00 | 0.05 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.35 | -0.41% | 0.83% | 6.6% |
| 2 | -0.22 | 0.25 | -0.43% | 0.65% | 5.1% |
| 5 | -0.21 | 0.20 | -0.40% | 0.54% | 4.3% |
| 10 | -0.08 | 0.31 | -0.15% | 0.48% | 3.8% |
| 20 | 0.09 | 0.45 | 0.16% | 0.43% | 3.4% |
| 40 | 0.24 | 0.59 | 0.45% | 0.39% | 3.1% |
| 60 | 0.35 | 0.69 | 0.64% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.17 | 0.24 | 0.23 | 0.20 | 0.17 | 0.19 | 0.16 | 0.18 | 0.17 | 0.19 | 0.19 | 0.16 | 0.15 | 0.15 | 0.17 | 0.17 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | -0.48 | -0.84 | -0.72 | -1.32 | -0.48 | -0.84 |
| 2023 | 0.32 | 1.88 | 1.55 | 1.38 | 0.84 | 1.88 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 1.97% against 1.27%).
- Against the market: long side -0.38% a year (Sharpe -0.12), short side 1.64% (Sharpe 0.55; positive = its names lagged the market); long share -30%. Raw: long 0.52%, short 0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 247% | 3.13% | 2.37 | 0.25 |
| mid | -33% | -0.42% | -0.30 | 0.33 |
| high | -114% | -1.44% | -1.26 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.278% | -21.9% | 210 |
| AFRM@2021-01-13 | AFRM | 0.235% | 18.5% | 379 |
| CDXS@2010-04-22 | CDXS | 0.228% | 18.0% | 252 |
| IOT@2021-12-15 | IOT | 0.227% | 17.9% | 249 |
| HAQ.U@2005-07-29 | ALT | 0.227% | 17.9% | 230 |
| SNTA@2007-02-06 | MDGL | -0.220% | -17.3% | 501 |
| QTRX@2017-12-07 | QTRX | 0.204% | 16.1% | 501 |
| NVAX@2004-01-02 | NVAX | -0.204% | -16.1% | 501 |
| TMDX@2019-05-02 | TMDX | 0.197% | 15.6% | 501 |
| MOTV@2021-02-01 | FRGE | 0.196% | 15.5% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00134 | 268.1% | -0.3596% | -14.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00286 | 109.2% | -0.3127% | -12.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00330 | 82.8% | -0.2734% | -10.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00329 | 68.5% | 0.2250% | 8.9% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | -0.00402 | -54.7% | 0.2198% | 8.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00110 | 198.9% | 0.2193% | 8.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00316 | 69.3% | -0.2191% | -8.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00155 | 135.8% | -0.2099% | -8.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00228 | 87.5% | -0.1998% | -7.9% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00295 | -61.5% | -0.1812% | -7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -20% of the gross P&L (10% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.67% against 0.68%).
- Against the market: long side -0.60% a year (Sharpe -0.20), short side 1.29% (Sharpe 0.44; positive = its names lagged the market); long share -87%. Raw: long 0.31%, short 0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 209% | 1.41% | 1.10 | 0.25 |
| mid | 57% | 0.39% | 0.30 | 0.33 |
| high | -166% | -1.12% | -1.06 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.338% | -50.0% | 210 |
| AFRM@2021-01-13 | AFRM | 0.303% | 44.9% | 379 |
| MSTR@2004-01-02 | MSTR | 0.241% | 35.7% | 501 |
| SNTA@2007-02-06 | MDGL | -0.223% | -33.0% | 501 |
| APLS@2017-11-09 | APLS | -0.219% | -32.5% | 501 |
| SEDG@2015-03-26 | SEDG | 0.197% | 29.2% | 501 |
| SPWRA@2008-09-30 | SPWR | -0.191% | -28.2% | 461 |
| MASI@2007-08-08 | MASI | 0.188% | 27.7% | 501 |
| TPTX@2019-04-17 |  | -0.187% | -27.7% | 168 |
| AEHR@2004-01-02 | AEHR | -0.183% | -27.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00219 | 198.9% | -0.4363% | -32.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00286 | 135.8% | -0.3885% | -28.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00135 | 268.1% | -0.3622% | -27.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00260 | 118.4% | -0.3075% | -22.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00284 | 87.5% | -0.2482% | -18.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00246 | 82.8% | -0.2035% | -15.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00178 | 109.2% | -0.1949% | -14.5% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00280 | 68.5% | 0.1915% | 14.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00197 | 93.9% | -0.1851% | -13.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00250 | -70.5% | -0.1762% | -13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.47 | -0.15 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **3,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
