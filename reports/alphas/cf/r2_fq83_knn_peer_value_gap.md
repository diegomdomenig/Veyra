# r2_fq83_knn_peer_value_gap

Median ln(EV / gross profit) of the 20 nearest firms (other CIKs) in a space of 11 z-scored fundamentals (size, margins, SG&A and R&D intensity, revenue growth, asset mix, leverage, turnover, capex intensity), formed monthly, less the firm's own; daily EV at the previous close; ex-financials (variant a).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.41 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.29 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 11% / -14% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.29 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.29 |
| residual Sharpe after momentum and reversal | 0.41 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.28 |
| rank IC x 100 | -0.16 | -0.27 |
| IC t-stat | -0.42 | -0.59 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.37 |
| Sharpe, gross, best-net half-life | 0.31 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.31 | **0.41** | -0.21 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.29 | 0.38 | -0.24 | 0.06 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.09 | -0.33 | -0.18 | -0.01 | 0.10 | -0.29 | -0.06 | -0.34 | 0.01 | 0.39 | 0.49 | 0.42 | 0.42 | -0.30 | 0.65 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.29 | 0.10% | 0.64% | 5.1% |
| 2 | 0.08 | 0.28 | 0.28% | 0.42% | 3.3% |
| 5 | 0.11 | 0.29 | 0.37% | 0.37% | 2.9% |
| 10 | 0.12 | 0.29 | 0.40% | 0.34% | 2.7% |
| 20 | 0.15 | 0.31 | 0.51% | 0.33% | 2.6% |
| 40 | 0.13 | 0.29 | 0.43% | 0.31% | 2.5% |
| 60 | 0.13 | 0.29 | 0.45% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.19 | -0.25 | -0.27 | -0.29 | -0.29 | -0.29 | -0.30 | -0.35 | -0.38 | -0.37 | -0.36 | -0.35 | -0.34 | -0.33 | -0.39 | -0.42 | -0.44 | -0.40 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.00 | 0.19 | 0.04 | 0.19 | -0.04 | 0.19 | 0.04 |
| 2023 | -0.33 | 0.52 | 0.32 | 0.44 | 0.13 | 0.52 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.31

- Top 1% of name-days: -16% of the gross P&L (11% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.99% against 1.09%).
- Against the market: long side 0.33% a year (Sharpe 0.16), short side 0.77% (Sharpe 0.28; positive = its names lagged the market); long share 30%. Raw: long 1.24%, short -0.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.15% | -0.09 | 0.31 |
| mid | 8% | 0.08% | 0.05 | 0.33 |
| high | 106% | 1.15% | 0.65 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | 0.222% | 20.4% | 231 |
| OM@2020-09-15 | OM | 0.161% | 14.8% | 129 |
| ELF@2016-09-22 | ELF | -0.151% | -13.9% | 501 |
| CUTR@2004-03-31 | CUTR | -0.149% | -13.7% | 461 |
| NSTG@2013-06-26 | NSTG | 0.134% | 12.3% | 376 |
| INGN@2014-02-14 | INGN | -0.131% | -12.0% | 461 |
| CRS@2004-01-02 | CRS | -0.121% | -11.1% | 501 |
| AVYA@2018-01-17 | AVYA | -0.117% | -10.7% | 104 |
| BLNK@2018-02-14 | BLNK | 0.110% | 10.1% | 419 |
| ATI@2004-01-02 | ATI | -0.108% | -9.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00238 | 69.4% | 0.1652% | 7.6% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00248 | -49.9% | 0.1237% | 5.7% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00218 | 54.1% | -0.1179% | -5.5% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00204 | -57.7% | -0.1177% | -5.4% |  |
| 2023-07-27 | TPIC@2016-07-22 | TPIC | -0.00291 | -38.1% | 0.1107% | 5.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00208 | 52.6% | 0.1097% | 5.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00156 | 68.5% | -0.1069% | -4.9% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00185 | -54.8% | -0.1012% | -4.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00120 | -83.1% | 0.0998% | 4.6% | yes |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | -0.00217 | -45.0% | 0.0976% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: -75%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.94% against 0.99%).
- Against the market: long side 0.26% a year (Sharpe 0.12), short side 0.74% (Sharpe 0.26; positive = its names lagged the market); long share 26%. Raw: long 1.18%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.34% | -0.21 | 0.31 |
| mid | 23% | 0.22% | 0.13 | 0.33 |
| high | 112% | 1.11% | 0.63 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | 0.159% | 16.0% | 129 |
| ELF@2016-09-22 | ELF | -0.156% | -15.7% | 501 |
| TDOC@2015-07-01 | TDOC | -0.149% | -15.0% | 459 |
| CUTR@2004-03-31 | CUTR | -0.140% | -14.1% | 461 |
| TMDX@2019-05-02 | TMDX | -0.131% | -13.2% | 501 |
| NSTG@2013-06-26 | NSTG | 0.129% | 13.0% | 376 |
| INGN@2014-02-14 | INGN | -0.120% | -12.1% | 461 |
| CRS@2004-01-02 | CRS | -0.115% | -11.5% | 501 |
| AGYS@2004-01-02 | AGYS | -0.111% | -11.2% | 501 |
| AVYA@2018-01-17 | AVYA | -0.111% | -11.1% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00228 | 69.4% | 0.1582% | 8.0% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00208 | -60.9% | 0.1266% | 6.4% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00272 | -44.2% | 0.1201% | 6.1% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00204 | -57.7% | -0.1180% | -6.0% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00167 | 68.5% | -0.1145% | -5.8% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00224 | -49.9% | 0.1118% | 5.7% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00206 | 54.1% | -0.1117% | -5.7% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00209 | 52.6% | 0.1102% | 5.6% |  |
| 2023-07-27 | TPIC@2016-07-22 | TPIC | -0.00287 | -38.1% | 0.1092% | 5.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00155 | 68.4% | -0.1060% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.03 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **6,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
