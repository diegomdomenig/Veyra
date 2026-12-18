# r2_fs29_cover_vs_bs_gap__dec_h21

Decrease leg held 21 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.57 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 345% / 20% / 102% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / -0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.41 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.41 |
| residual Sharpe after momentum and reversal | 0.57 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.43 |
| rank IC x 100 | -0.16 | -0.11 |
| IC t-stat | -0.86 | -0.62 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.41 |
| Sharpe, gross, best-net half-life | 0.18 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.01 |
| best-net half-life | 60 | 40 |
| style R² | 0.30 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.57** | -0.16 | 0.02 | 0.12 |
| unsmoothed (h0) | 0.34 | 0.39 | -0.13 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.21 | 0.04 | -0.03 | 0.03 | -0.33 | -0.01 | -0.32 | 0.02 | 0.24 | 0.28 | 0.39 | 0.28 | -0.29 | 0.30 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.34 | -2.51% | 3.74% | 29.7% |
| 2 | -0.59 | 0.30 | -2.39% | 3.34% | 26.5% |
| 5 | -0.57 | 0.39 | -1.84% | 2.85% | 22.6% |
| 10 | -0.50 | 0.35 | -1.37% | 2.08% | 16.5% |
| 20 | -0.17 | 0.43 | -0.36% | 0.99% | 7.9% |
| 40 | -0.15 | 0.17 | -0.28% | 0.36% | 2.9% |
| 60 | -0.14 | 0.18 | -0.26% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.21 | -0.27 | -0.34 | -0.22 | -0.29 | -0.27 | -0.23 | -0.10 | -0.06 | -0.09 | -0.21 | -0.26 | -0.56 | -0.62 | -0.51 | -0.44 | -0.37 | -0.42 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 0.16 | -0.48 | 0.71 | -0.25 | 0.88 | 0.47 |
| 2013 | -0.79 | 0.63 | -0.17 | 0.22 | -1.16 | 0.34 | -0.09 |
| 2014 | 0.46 | -0.31 | -1.11 | 0.71 | -0.15 | -0.16 | -0.58 |
| 2015 | 0.28 | 0.61 | 0.04 | 0.98 | -0.07 | -0.07 | -0.38 |
| 2016 | 0.07 | 1.75 | 1.17 | -0.29 | -1.06 | 2.50 | 2.17 |
| 2017 | -0.22 | 1.10 | 0.32 | 0.77 | -0.57 | -0.62 | -0.98 |
| 2018 | -0.04 | -0.65 | -1.25 | -1.20 | -2.24 | -0.45 | -0.78 |
| 2019 | -0.69 | 0.25 | -0.32 | -1.32 | -2.43 | 0.33 | 0.02 |
| 2020 | 0.44 | -0.60 | -1.05 | -0.03 | -0.63 | -1.58 | -1.82 |
| 2021 | -0.36 | 1.76 | 1.20 | 3.02 | 2.08 | 1.54 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 345% of the gross P&L (20% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.78% against 0.89%).
- Against the market: long side 1.61% a year (Sharpe 0.70), short side -0.73% (Sharpe -0.49; positive = its names lagged the market); long share 183%. Raw: long 9.48%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.24% | -0.18 | 0.30 |
| mid | 46% | 0.41% | 0.31 | 0.34 |
| high | 81% | 0.72% | 0.56 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | 0.132% | 14.8% | 992 |
| PANL@2004-01-02 | OLED | 0.126% | 14.2% | 1899 |
| HPQ@2004-01-02 | HPQ | 0.115% | 12.9% | 1252 |
| TRGP@2010-12-07 | TRGP | 0.114% | 12.9% | 2223 |
| KFY@2004-01-02 | KFY | 0.111% | 12.5% | 2324 |
| JBL@2004-01-02 | JBL | 0.106% | 11.9% | 2222 |
| SGMS@2004-01-02 | SGMS | 0.102% | 11.5% | 1431 |
| DVA@2004-01-02 | DVA | 0.098% | 11.0% | 2320 |
| LOW@2004-01-02 | LOW | 0.095% | 10.7% | 2277 |
| FRTA@2016-10-20 | FRTA | -0.093% | -10.5% | 392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00716 | 91.1% | 0.6518% | 7.3% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.01554 | 39.3% | 0.6112% | 6.9% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.02842 | 16.4% | 0.4664% | 5.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00730 | 58.3% | 0.4251% | 4.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00574 | 71.9% | 0.4130% | 4.7% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | 0.01186 | 31.5% | 0.3735% | 4.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.03003 | 12.4% | 0.3723% | 4.2% |  |
| 2012-02-10 | NUAN@2004-01-02 | NUAN | 0.02795 | -13.0% | -0.3630% | -4.1% |  |
| 2020-11-09 | TRGP@2010-12-07 | TRGP | 0.02284 | 15.5% | 0.3531% | 4.0% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | 0.00727 | 46.5% | 0.3378% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 216% of the gross P&L (31% of the absolute contributions); top 10 names: 143%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.61% against 1.47%).
- Against the market: long side 1.81% a year (Sharpe 0.42), short side -0.35% (Sharpe -0.11; positive = its names lagged the market); long share 124%. Raw: long 9.05%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | -1.20% | -0.41 | 0.28 |
| mid | 105% | 1.55% | 0.49 | 0.31 |
| high | 77% | 1.13% | 0.41 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.498% | 33.8% | 818 |
| LAKE@2004-01-02 | LAKE | 0.416% | 28.3% | 139 |
| ORCL@2004-01-02 | ORCL | 0.398% | 27.0% | 789 |
| MU@2004-01-02 | MU | -0.336% | -22.8% | 811 |
| CTRN@2005-05-18 | CTRN | 0.325% | 22.1% | 808 |
| CMC@2004-01-02 | CMC | 0.299% | 20.3% | 534 |
| PLCE@2004-01-02 | PLCE | 0.270% | 18.4% | 813 |
| RHAT@2004-01-02 |  | 0.249% | 16.9% | 628 |
| SIG@2004-11-16 | SIG | -0.243% | -16.5% | 804 |
| HPQ@2004-01-02 | HPQ | 0.235% | 15.9% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-10-06 | ZUMZ@2005-05-06 | ZUMZ | 0.17862 | 15.8% | 2.8158% | 19.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.03470 | 72.5% | -2.5170% | -17.1% |  |
| 2014-01-10 | FRAN@2011-07-22 | FRAN | 0.10149 | 24.4% | 2.4812% | 16.9% |  |
| 2014-01-14 | GME@2004-01-02 | GME | 0.11037 | -19.9% | -2.1943% | -14.9% |  |
| 2020-06-25 | NNVC@2013-09-25 | NNVC | -0.09445 | 20.1% | -1.8996% | -12.9% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.24113 | 7.5% | 1.8042% | 12.3% |  |
| 2020-06-24 | LAKE@2004-01-02 | LAKE | 0.11002 | 16.3% | 1.7901% | 12.2% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | 0.04233 | 33.9% | 1.4331% | 9.7% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.11217 | 11.7% | -1.3141% | -8.9% |  |
| 2019-10-14 | BKE@2004-01-02 | BKE | -0.37196 | -3.4% | 1.2514% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.46 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **11,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
