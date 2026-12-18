# r2_ma26_aday_beta_spread__h2

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the main held over the A-day and the session after it.

Family MA, catalogue idea MA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.58 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 10% / -14% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.65 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.65 |
| residual Sharpe after momentum and reversal | 0.63 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.69 |
| rank IC x 100 | 0.49 | 0.39 |
| IC t-stat | 1.70 | 0.76 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.86 |
| Sharpe, gross, best-net half-life | 0.62 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.34 |
| best-net half-life | 20 | 60 |
| style R² | 0.38 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.63** | 0.03 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.62 | 0.69 | -0.04 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.22 | -0.34 | -0.11 | -0.11 | -0.33 | 0.06 | 0.07 | -0.20 | 0.27 | 0.20 | 0.31 | 0.46 | 0.32 | -0.17 | 0.38 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 0.62 | -2.10% | 2.73% | 21.7% |
| 2 | -1.25 | 0.03 | -1.94% | 1.84% | 14.6% |
| 5 | -0.21 | 0.57 | -0.36% | 1.12% | 8.9% |
| 10 | 0.29 | 0.61 | 0.50% | 0.30% | 2.4% |
| 20 | 0.30 | 0.62 | 0.51% | 0.29% | 2.3% |
| 40 | 0.28 | 0.59 | 0.47% | 0.28% | 2.2% |
| 60 | 0.28 | 0.60 | 0.47% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.33 | -0.15 | -0.28 | 0.01 | 0.17 | 0.13 | -0.08 | -0.07 | 0.39 | 0.34 | -0.23 | -0.45 | 0.51 | 0.62 | 0.13 | -0.25 | 0.25 | 0.09 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.39 | 1.31 | 1.01 | 1.16 | -1.43 | 1.31 | 1.01 |
| 2023 | 0.59 | -0.21 | -0.56 | 0.07 | -2.14 | -0.21 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: -54% of the gross P&L (10% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.97% against 1.05%).
- Against the market: long side 1.00% a year (Sharpe 0.69), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 94%. Raw: long 1.89%, short -0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.71% | 0.61 | 0.33 |
| mid | -7% | -0.07% | -0.09 | 0.33 |
| high | 39% | 0.41% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.145% | 13.8% | 377 |
| PRVB@2018-07-24 |  | -0.136% | -13.0% | 79 |
| CDLX@2018-02-09 | CDLX | 0.108% | 10.3% | 290 |
| GSAH@2018-07-30 | VRT | -0.105% | -10.1% | 501 |
| ELF@2016-09-22 | ELF | -0.092% | -8.8% | 501 |
| BBIO@2019-06-27 | BBIO | 0.080% | 7.6% | 501 |
| TSE@2014-06-12 | TSE | -0.078% | -7.5% | 501 |
| APAT@2004-01-02 | CLFD | 0.078% | 7.5% | 309 |
| OM@2020-09-15 | OM | -0.075% | -7.2% | 144 |
| ARQT@2020-01-31 | ARQT | -0.073% | -7.0% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00114 | 259.7% | -0.2953% | -14.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00172 | -67.2% | 0.1153% | 5.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00092 | 99.7% | 0.0917% | 4.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00034 | 268.1% | -0.0906% | -4.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00108 | -83.1% | 0.0898% | 4.3% | yes |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00140 | 49.9% | 0.0696% | 3.3% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00107 | 60.7% | -0.0652% | -3.1% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00121 | -53.4% | 0.0646% | 3.1% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00127 | 50.7% | -0.0646% | -3.1% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00104 | 58.8% | 0.0610% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.77% against 0.70%).
- Against the market: long side 0.32% a year (Sharpe 0.39), short side 0.39% (Sharpe 0.68; positive = its names lagged the market); long share 45%. Raw: long -2.19%, short 2.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.39% | 0.56 | 0.08 |
| mid | -19% | -0.13% | -0.26 | 0.08 |
| high | 64% | 0.45% | 0.74 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.122% | -17.4% | 20 |
| CDLX@2018-02-09 | CDLX | 0.080% | 11.5% | 73 |
| AXNX@2018-10-31 | AXNX | 0.066% | 9.5% | 125 |
| KCAC@2020-08-17 | QS | -0.064% | -9.1% | 91 |
| STNE@2018-10-25 | STNE | -0.061% | -8.7% | 125 |
| APAT@2004-01-02 | CLFD | 0.055% | 7.8% | 77 |
| ERI@2014-09-22 | CZR | 0.053% | 7.5% | 125 |
| HEES@2006-01-31 | HEES | -0.051% | -7.2% | 125 |
| PENN@2004-01-02 | PENN | 0.049% | 6.9% | 125 |
| CVNA@2017-04-28 | CVNA | 0.048% | 6.9% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00090 | 259.7% | -0.2339% | -16.8% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00116 | -67.2% | 0.0778% | 5.6% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00093 | 81.7% | 0.0757% | 5.4% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00121 | 50.7% | -0.0614% | -4.4% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00111 | -53.4% | 0.0594% | 4.3% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00080 | 71.8% | 0.0575% | 4.1% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00114 | -49.9% | -0.0568% | -4.1% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00092 | 58.8% | 0.0540% | 3.9% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00160 | 32.3% | -0.0516% | -3.7% |  |
| 2022-11-10 | PETQ@2017-07-21 | PETQ | -0.00132 | 36.4% | -0.0478% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.13 | 0.28 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **4,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
