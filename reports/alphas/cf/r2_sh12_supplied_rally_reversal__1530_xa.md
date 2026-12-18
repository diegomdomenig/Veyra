# r2_sh12_supplied_rally_reversal__1530_xa

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form, the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on a of d, max(z1530, 0), z1530, RR_5 / sigma and RR_21 / sigma (through t-1).

Family SH, catalogue idea SH12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.74** |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.72 / 1.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.40 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.11 |
| Sharpe, net, traded one session later | -1.50 |
| Sharpe, net of the cost model ($100M) | -3.87 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 15.2% |
| cost-model cost a year | 5.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.74 | 1.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.66 | 1.29 |
| residual Sharpe after momentum and reversal | 1.72 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.39 |
| rank IC x 100 | 0.23 | 0.21 |
| IC t-stat | 2.33 | 1.94 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.72 |
| Sharpe, gross, best-net half-life | 0.49 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.74 | **1.72** | 0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.66 | 1.64 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | -0.05 | 0.01 | -0.05 | -0.04 | -0.01 | -0.10 | 0.05 | 0.01 | 0.03 | 0.09 | 0.04 | 0.08 | 0.00 | 0.03 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.95 | 1.66 | -16.28% | 18.29% | 145.2% |
| 2 | -6.11 | 1.74 | -7.14% | 8.92% | 70.8% |
| 5 | -4.11 | 1.29 | -4.51% | 5.67% | 45.0% |
| 10 | -2.96 | 0.96 | -3.23% | 4.03% | 32.0% |
| 20 | -2.03 | 0.76 | -2.32% | 2.93% | 23.2% |
| 40 | -1.21 | 0.76 | -1.51% | 2.20% | 17.5% |
| 60 | -1.08 | 0.49 | -1.49% | 1.91% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.26 | 0.15 | -0.13 | -0.00 | 0.04 | 0.02 | 0.11 | -0.01 | 0.04 | 0.11 | 0.06 | -0.05 | -0.02 | -0.02 | 0.15 | -0.01 | -0.03 | -0.11 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.15 | 2.58 | -5.04 | 2.07 | -11.83 | 1.64 | 0.02 |
| 2023 | 0.32 | 0.84 | -7.27 | 1.26 | -12.05 | -0.62 | -2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.74

- Top 1% of name-days: 9% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 1.54% against 2.03%).
- Against the market: long side 1.54% a year (Sharpe 1.69), short side 0.48% (Sharpe 0.50; positive = its names lagged the market); long share 76%. Raw: long 2.47%, short -0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.37% | 1.59 | 0.33 |
| mid | 17% | 0.34% | 0.44 | 0.34 |
| high | 15% | 0.31% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.137% | 6.8% | 501 |
| MARA@2014-07-28 | MARA | -0.127% | -6.3% | 460 |
| NOVA@2019-07-25 | NOVA | -0.106% | -5.2% | 501 |
| RUBI@2014-04-02 | MGNI | 0.103% | 5.1% | 501 |
| CYTK@2004-04-29 | CYTK | -0.101% | -5.0% | 483 |
| RIVN@2021-11-10 | RIVN | 0.100% | 4.9% | 270 |
| AEHR@2004-01-02 | AEHR | -0.090% | -4.5% | 501 |
| PRTA@2012-12-21 | PRTA | 0.088% | 4.4% | 501 |
| GSAH@2018-07-30 | VRT | -0.088% | -4.4% | 501 |
| UPST@2020-12-16 | UPST | 0.086% | 4.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00188 | 87.5% | 0.1649% | 4.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00174 | -80.4% | 0.1400% | 3.5% | yes |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00177 | 65.6% | 0.1160% | 2.9% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00172 | 65.7% | 0.1127% | 2.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00114 | 97.0% | 0.1105% | 2.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00041 | 268.1% | 0.1094% | 2.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00129 | 81.7% | 0.1053% | 2.6% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00167 | -60.9% | -0.1014% | -2.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00108 | 93.9% | 0.1014% | 2.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00120 | 82.5% | -0.0993% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.66

- Top 1% of name-days: 103% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.67% against 2.26%).
- Against the market: long side 1.28% a year (Sharpe 1.03), short side 0.98% (Sharpe 0.76; positive = its names lagged the market); long share 57%. Raw: long 2.21%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.46% | 1.54 | 0.33 |
| mid | 1% | 0.03% | 0.03 | 0.34 |
| high | 34% | 0.76% | 1.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.158% | 7.0% | 501 |
| SDGR@2020-02-06 | SDGR | -0.134% | -6.0% | 501 |
| EPAM@2012-02-08 | EPAM | 0.115% | 5.1% | 501 |
| FATE@2013-10-01 | FATE | 0.113% | 5.0% | 376 |
| MARA@2014-07-28 | MARA | -0.110% | -4.9% | 460 |
| NOVA@2019-07-25 | NOVA | -0.102% | -4.5% | 501 |
| GSAH@2018-07-30 | VRT | -0.098% | -4.3% | 501 |
| BLI@2004-01-02 | BIG | -0.097% | -4.3% | 461 |
| OMCL@2004-01-02 | OMCL | -0.089% | -3.9% | 501 |
| FCBP@2004-01-02 |  | 0.088% | 3.9% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00218 | 87.5% | 0.1906% | 4.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00073 | 198.9% | 0.1459% | 3.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00190 | 67.7% | 0.1287% | 2.9% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00230 | 50.6% | 0.1164% | 2.6% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | 0.00238 | 48.4% | 0.1152% | 2.6% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00235 | 46.5% | -0.1093% | -2.4% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.00252 | -42.7% | 0.1075% | 2.4% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00152 | 69.7% | 0.1062% | 2.4% |  |
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00216 | -48.3% | 0.1043% | 2.3% |  |
| 2022-04-08 | BCRX@2004-01-02 | BCRX | -0.00258 | -37.8% | 0.0976% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.27 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **2,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
