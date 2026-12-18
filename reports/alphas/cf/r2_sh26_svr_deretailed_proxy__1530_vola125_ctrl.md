# r2_sh26_svr_deretailed_proxy__1530_vola125_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: as __1530_vola_ctrl (SH9's a, both sides), volume at least 1.25 times normal (the SH9-equivalent of __1530_vol125_noret).

Family SH, catalogue idea SH26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.14 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.29 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 13% / -19% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.66% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.95 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.96 | 0.93 |
| residual Sharpe after momentum and reversal | 1.14 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.05 |
| rank IC x 100 | 0.02 | 0.00 |
| IC t-stat | 0.12 | 0.01 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.41 |
| Sharpe, gross, best-net half-life | 1.15 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.15 | **1.14** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.96 | 0.94 | 0.01 | 0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.25 | -0.22 | 0.02 | -0.09 | -0.20 | -0.04 | -0.10 | -0.18 | 0.30 | -0.04 | 0.23 | 0.13 | 0.23 | -0.18 | 0.27 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.98 | 0.96 | -15.14% | 16.97% | 134.7% |
| 2 | -3.29 | 0.17 | -6.45% | 6.53% | 51.8% |
| 5 | -1.91 | 0.08 | -3.70% | 3.60% | 28.6% |
| 10 | -1.12 | 0.29 | -2.05% | 2.32% | 18.4% |
| 20 | -0.38 | 0.68 | -0.65% | 1.57% | 12.5% |
| 40 | 0.08 | 0.91 | 0.13% | 1.14% | 9.1% |
| 60 | 0.42 | 1.15 | 0.70% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.32 | -0.09 | 0.22 | -0.04 | -0.44 | -0.17 | 0.05 | -0.16 | -0.27 | -0.27 | 0.20 | 0.29 | 0.08 | -0.01 | 0.16 | -0.20 | 0.15 | -0.05 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.08 | 1.66 | 0.97 | 1.18 | -6.69 | 1.66 | 0.97 |
| 2023 | 0.13 | 0.56 | -0.23 | 0.74 | -7.26 | 0.56 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.15

- Top 1% of name-days: 25% of the gross P&L (13% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.06% against 1.93%).
- Against the market: long side 1.28% a year (Sharpe 1.28), short side 0.66% (Sharpe 0.64; positive = its names lagged the market); long share 66%. Raw: long 2.16%, short -0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.75% | 0.73 | 0.34 |
| mid | 12% | 0.24% | 0.22 | 0.34 |
| high | 49% | 0.95% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.147% | 7.6% | 439 |
| VTYX@2021-10-21 | VTYX | -0.123% | -6.4% | 230 |
| BBIO@2019-06-27 | BBIO | -0.106% | -5.5% | 501 |
| PTAC@2020-01-13 | PRCH | -0.106% | -5.5% | 83 |
| UPST@2020-12-16 | UPST | 0.105% | 5.5% | 501 |
| TREE@2008-08-21 | TREE | -0.101% | -5.2% | 501 |
| SMCI@2007-03-29 | SMCI | -0.096% | -5.0% | 376 |
| KOD@2018-10-04 | KOD | -0.093% | -4.8% | 40 |
| CDLX@2018-02-09 | CDLX | -0.093% | -4.8% | 293 |
| PCT@2021-03-18 | PCT | 0.091% | 4.7% | 106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00138 | 198.9% | 0.2745% | 7.2% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | -0.00319 | -56.4% | 0.1801% | 4.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00189 | 79.2% | -0.1496% | -3.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00174 | -80.4% | -0.1400% | -3.7% | yes |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00172 | -80.6% | -0.1384% | -3.6% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00163 | 82.8% | -0.1350% | -3.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00211 | -61.5% | -0.1298% | -3.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00125 | 97.0% | -0.1209% | -3.2% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00236 | 49.2% | 0.1161% | 3.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00070 | 165.7% | 0.1159% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 16% of the gross P&L (22% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.28% against 2.09%).
- Against the market: long side 3.19% a year (Sharpe 1.72), short side -1.10% (Sharpe -0.60; positive = its names lagged the market); long share 153%. Raw: long 4.12%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.86% | 0.58 | 0.35 |
| mid | -6% | -0.11% | -0.07 | 0.34 |
| high | 65% | 1.35% | 1.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | -0.349% | -16.7% | 500 |
| RXDX@2021-03-12 |  | 0.277% | 13.3% | 178 |
| TMDX@2019-05-02 | TMDX | -0.219% | -10.5% | 501 |
| AEHR@2004-01-02 | AEHR | -0.218% | -10.5% | 501 |
| SILK@2019-04-04 | SILK | 0.187% | 8.9% | 501 |
| SI@2019-11-07 | SI | 0.180% | 8.6% | 314 |
| CTLT@2014-07-31 | CTLT | -0.159% | -7.6% | 501 |
| RUBI@2014-04-02 | MGNI | -0.154% | -7.4% | 501 |
| GSAH@2018-07-30 | VRT | -0.147% | -7.0% | 501 |
| LMND@2020-07-02 | LMND | -0.138% | -6.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00670 | 82.5% | -0.5531% | -13.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00208 | 165.7% | 0.3452% | 8.3% |  |
| 2022-11-28 | SI@2019-11-07 | SI | -0.02693 | -11.1% | 0.2994% | 7.2% |  |
| 2023-11-27 | IRBT@2005-11-09 | IRBT | -0.01615 | -17.2% | 0.2775% | 6.7% |  |
| 2023-11-27 | SVFC@2021-03-09 | SYM | 0.01604 | 13.1% | 0.2108% | 5.1% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00278 | 69.7% | 0.1942% | 4.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00284 | 68.5% | 0.1941% | 4.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00251 | 75.9% | -0.1905% | -4.6% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00288 | 65.6% | -0.1889% | -4.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00224 | 82.8% | -0.1850% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.07 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **4,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
