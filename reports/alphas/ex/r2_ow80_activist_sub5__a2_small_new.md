# r2_ow80_activist_sub5__a2_small_new

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, NEW positions only.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 686% / 44% / 307% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0297 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / -0.62% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.27 |
| residual Sharpe after momentum and reversal | 0.22 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.24 |
| rank IC x 100 | 0.47 | 0.01 |
| IC t-stat | 2.32 | 0.06 |
| P&L t-stat, gross, unsmoothed | -0.88 | -0.86 |
| Sharpe, gross, best-net half-life | 0.21 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.22** | -0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.26 | -0.25 | 0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.06 | 0.01 | 0.01 | 0.01 | 0.07 | -0.04 | 0.00 | 0.02 | 0.03 | -0.05 | 0.00 | -0.00 | 0.01 | 0.01 | 0.04 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.26 | -3.17% | 1.01% | 8.0% |
| 2 | -0.35 | -0.21 | -2.56% | 0.80% | 6.3% |
| 5 | -0.24 | -0.10 | -1.65% | 0.69% | 5.4% |
| 10 | -0.17 | -0.04 | -1.11% | 0.60% | 4.8% |
| 20 | -0.08 | 0.05 | -0.47% | 0.52% | 4.1% |
| 40 | 0.03 | 0.18 | 0.16% | 0.43% | 3.4% |
| 60 | 0.06 | 0.21 | 0.28% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.49 | 0.48 | 0.47 | 0.48 | 0.49 | 0.45 | 0.46 | 0.45 | 0.47 | 0.43 | 0.50 | 0.48 | 0.51 | 0.50 | 0.48 | 0.41 | 0.33 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.24 | 0.18 | 0.03 | 0.38 | 0.24 | 0.18 | 0.03 |
| 2013 | 1.02 | 0.77 | 0.62 | 0.82 | 0.61 | 0.77 | 0.62 |
| 2014 | 0.78 | 2.57 | 2.41 | 1.01 | 0.84 | 2.57 | 2.41 |
| 2015 | 0.29 | -0.36 | -0.53 | -0.02 | -0.25 | -0.36 | -0.53 |
| 2016 | -0.41 | -1.30 | -1.44 | -1.56 | -1.73 | -1.30 | -1.44 |
| 2017 | 0.90 | -0.83 | -0.98 | -0.11 | -0.25 | -0.83 | -0.98 |
| 2018 | -0.08 | -0.43 | -0.62 | 0.33 | 0.10 | -0.43 | -0.62 |
| 2019 | 1.25 | 0.12 | -0.04 | -1.18 | -1.34 | 0.12 | -0.04 |
| 2020 | -0.55 | 0.61 | 0.49 | -1.39 | -1.54 | 0.61 | 0.49 |
| 2021 | 0.39 | 0.80 | 0.64 | 0.10 | -0.08 | 0.80 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: 686% of the gross P&L (44% of the absolute contributions); top 10 names: 307%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.11% against 0.93%).
- Against the market: long side 1.65% a year (Sharpe 0.36), short side -0.62% (Sharpe -0.38; positive = its names lagged the market); long share 160%. Raw: long 9.42%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.30% | -0.08 | 0.45 |
| mid | 193% | 1.80% | 0.61 | 0.38 |
| high | -61% | -0.57% | -0.62 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOE@2004-01-02 | FOE | 0.464% | 49.7% | 2311 |
| RUBI@2014-04-02 | MGNI | 0.454% | 48.7% | 944 |
| NBIX@2004-01-02 | NBIX | 0.413% | 44.2% | 2454 |
| ABMD@2004-01-02 | ABMD | 0.359% | 38.4% | 2516 |
| SREV@2011-03-25 | SREV | 0.342% | 36.7% | 543 |
| NEWR@2014-12-12 | NEWR | 0.334% | 35.8% | 1532 |
| NAVI@2014-05-01 | NAVI | 0.287% | 30.7% | 1680 |
| PACB@2010-10-27 | PACB | -0.278% | -29.8% | 881 |
| CKP@2004-01-02 |  | 0.251% | 26.9% | 1110 |
| RLD@2010-07-16 |  | 0.241% | 25.8% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.04469 | -43.6% | -1.9495% | -20.9% |  |
| 2013-05-10 | SREV@2011-03-25 | SREV | 0.08948 | 21.4% | 1.9107% | 20.5% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.04441 | -39.7% | -1.7639% | -18.9% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.04196 | 38.5% | 1.6164% | 17.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01689 | 92.8% | 1.5671% | 16.8% |  |
| 2015-11-06 | BLDR@2005-06-22 | BLDR | 0.05631 | 23.9% | 1.3447% | 14.4% |  |
| 2014-05-12 | TSRO@2012-06-28 | TSRO | 0.06292 | 21.0% | 1.3209% | 14.2% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.02855 | -45.5% | -1.2984% | -13.9% |  |
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.05750 | 21.5% | 1.2373% | 13.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.01536 | 71.6% | 1.0995% | 11.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: -28% of the gross P&L (51% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.65% against -1.92%).
- Against the market: long side -1.54% a year (Sharpe -0.20), short side -0.18% (Sharpe -0.08; positive = its names lagged the market); long share 90%. Raw: long 5.80%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | -2.50% | -0.45 | 0.40 |
| mid | -81% | 1.56% | 0.27 | 0.37 |
| high | 51% | -0.98% | -0.80 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -1.073% | 55.8% | 1052 |
| UPWK@2018-10-03 | UPWK | -0.687% | 35.7% | 568 |
| DGI@2009-05-14 |  | 0.524% | -27.3% | 1412 |
| NNBR@2004-02-06 | NNBR | 0.487% | -25.3% | 1135 |
| EXTR@2004-01-02 | EXTR | -0.465% | 24.2% | 860 |
| TRMR@2013-06-27 |  | -0.438% | 22.8% | 167 |
| AVM@2004-01-02 |  | 0.435% | -22.6% | 2169 |
| NEWR@2014-12-12 | NEWR | 0.431% | -22.4% | 1514 |
| DXPE@2004-01-02 | DXPE | -0.417% | 21.7% | 2086 |
| DV@2004-01-02 | ATGE | 0.361% | -18.8% | 2442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-08 | CWH@2016-10-07 | CWH | 0.26412 | -16.1% | -4.2493% | 22.1% |  |
| 2012-10-24 | DHX@2007-07-18 | DHX | 0.33293 | 11.4% | 3.7888% | -19.7% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.08346 | 38.5% | 3.2148% | -16.7% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.07781 | -39.7% | -3.0905% | 16.1% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | 0.07270 | 37.3% | 2.7115% | -14.1% |  |
| 2014-03-13 | TSRO@2012-06-28 | TSRO | 0.08954 | 27.5% | 2.4618% | -12.8% |  |
| 2017-03-01 | IPXL@2004-01-02 | IPXL | 0.06957 | -34.7% | -2.4167% | 12.6% |  |
| 2012-12-06 | DGI@2009-05-14 | DGI | 0.34663 | 6.4% | 2.2327% | -11.6% |  |
| 2013-01-02 | DGI@2009-05-14 | DGI | 0.32188 | 6.5% | 2.0809% | -10.8% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | 0.06579 | 31.0% | 2.0372% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.26 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **72,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
