# r2_ma26_aday_beta_spread__w1000

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window (the catalogue's 1,260 capped by the 4-year rule).

Family MA, catalogue idea MA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.53 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 10% / -2% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.85 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.85 |
| residual Sharpe after momentum and reversal | 0.61 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.82 |
| rank IC x 100 | 0.21 | 0.85 |
| IC t-stat | 0.60 | 1.15 |
| P&L t-stat, gross, unsmoothed | 0.02 | 1.25 |
| Sharpe, gross, best-net half-life | 0.62 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.61** | 0.04 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.01 | 0.05 | -0.02 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.23 | -0.33 | -0.13 | -0.11 | -0.34 | 0.13 | 0.08 | -0.13 | 0.26 | 0.24 | 0.36 | 0.47 | 0.33 | -0.18 | 0.40 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.78 | 0.01 | -3.10% | 3.07% | 24.4% |
| 2 | -1.41 | 0.01 | -2.07% | 1.95% | 15.5% |
| 5 | -0.56 | 0.34 | -0.94% | 1.29% | 10.2% |
| 10 | 0.27 | 0.59 | 0.45% | 0.28% | 2.2% |
| 20 | 0.30 | 0.62 | 0.50% | 0.27% | 2.2% |
| 40 | 0.26 | 0.58 | 0.41% | 0.27% | 2.2% |
| 60 | 0.23 | 0.56 | 0.36% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.67 | 0.06 | 0.19 | -0.61 | 0.18 | 0.21 | 0.30 | -0.31 | -0.00 | 0.44 | -0.34 | -1.17 | 0.03 | 0.24 | 0.37 | 0.23 | -0.23 | 1.03 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.20 | 1.47 | 1.17 | 0.55 | -3.67 | 1.47 | 1.17 |
| 2023 | 0.21 | -0.47 | -0.82 | -0.47 | -3.90 | -0.47 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: -81% of the gross P&L (10% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.87% against 1.02%).
- Against the market: long side 0.93% a year (Sharpe 0.62), short side 0.10% (Sharpe 0.10; positive = its names lagged the market); long share 90%. Raw: long 1.83%, short -0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.77% | 0.70 | 0.33 |
| mid | 15% | 0.15% | 0.19 | 0.33 |
| high | 10% | 0.10% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.171% | 16.8% | 377 |
| PRVB@2018-07-24 |  | -0.151% | -14.8% | 79 |
| GSAH@2018-07-30 | VRT | -0.109% | -10.7% | 501 |
| LPG@2014-05-08 | LPG | -0.098% | -9.7% | 501 |
| NVAX@2004-01-02 | NVAX | 0.093% | 9.1% | 501 |
| CDLX@2018-02-09 | CDLX | 0.089% | 8.8% | 290 |
| ARQT@2020-01-31 | ARQT | -0.088% | -8.6% | 251 |
| ELF@2016-09-22 | ELF | -0.087% | -8.6% | 501 |
| BBIO@2019-06-27 | BBIO | 0.084% | 8.2% | 501 |
| RETA@2016-05-26 |  | 0.078% | 7.7% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00126 | 259.7% | -0.3263% | -16.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00176 | -67.2% | 0.1184% | 5.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00065 | 135.8% | 0.0889% | 4.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00103 | -83.1% | 0.0857% | 4.2% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00042 | 198.9% | 0.0841% | 4.2% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00140 | 49.9% | 0.0697% | 3.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00091 | 69.3% | -0.0634% | -3.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00078 | -80.4% | 0.0628% | 3.1% | yes |
| 2022-02-23 | GSAH@2018-07-30 | VRT | -0.00163 | -36.7% | 0.0598% | 3.0% |  |
| 2023-08-23 | FL@2004-01-02 | FL | 0.00210 | -28.3% | -0.0593% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -3925% of the gross P&L (11% of the absolute contributions); top 10 names: 732%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against 0.01%).
- Against the market: long side -0.00% a year (Sharpe -0.01), short side 0.02% (Sharpe 0.05; positive = its names lagged the market); long share -14%. Raw: long 4.38%, short -4.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5531% | 0.59% | 1.35 | 0.04 |
| mid | -2794% | -0.30% | -0.89 | 0.04 |
| high | -2637% | -0.28% | -0.66 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.043% | 401.3% | 28 |
| GLNG@2004-01-02 | GLNG | 0.035% | 332.0% | 64 |
| OEC@2014-07-25 | OEC | -0.035% | -329.4% | 64 |
| CDLX@2018-02-09 | CDLX | 0.035% | 328.0% | 37 |
| FPTB@2004-01-02 | BANC | -0.035% | -327.5% | 64 |
| NVAX@2004-01-02 | NVAX | 0.034% | 323.7% | 64 |
| TMDX@2019-05-02 | TMDX | 0.034% | 323.6% | 64 |
| VTNR@2013-02-13 | VTNR | -0.034% | -318.8% | 44 |
| EBIX@2004-01-02 | EBIX | -0.033% | -305.9% | 61 |
| ACAD@2004-05-27 | ACAD | 0.032% | 305.0% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00057 | 135.8% | 0.0776% | 366.5% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00115 | 50.7% | -0.0583% | -275.5% |  |
| 2022-11-10 | EBIX@2004-01-02 | EBIX | -0.00118 | 42.1% | -0.0497% | -234.6% |  |
| 2023-05-05 | EVA@2015-04-29 | EVA | -0.00171 | 28.5% | -0.0489% | -230.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00059 | 81.7% | 0.0483% | 227.9% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00089 | -53.4% | 0.0475% | 224.5% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00098 | -45.6% | 0.0449% | 211.9% |  |
| 2022-11-04 | PAMT@2012-03-22 | HEAR | -0.00187 | 23.7% | -0.0443% | -209.4% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00048 | 87.8% | -0.0425% | -200.9% |  |
| 2023-11-14 | IMMY@2013-02-08 | HROW | -0.00117 | -36.0% | 0.0422% | 199.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.20 | -0.47 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **4,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
