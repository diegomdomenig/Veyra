# r2_in50_vest_retention__yoy_xmr

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier, W = 30, H = 63; its residual each session on the ranks of 12-1 momentum and 1-month reversal.

Family IN, catalogue idea IN50; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 12% / 56% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.15 |
| residual Sharpe after momentum and reversal | 0.39 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.32 |
| rank IC x 100 | 0.26 | 0.42 |
| IC t-stat | 1.37 | 1.90 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.25 |
| Sharpe, gross, best-net half-life | 0.45 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.39** | 0.12 | -0.00 | 0.18 |
| unsmoothed (h0) | -0.30 | -0.38 | 0.11 | -0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | -0.11 | 0.09 | -0.06 | -0.21 | 0.36 | 0.05 | 0.24 | 0.22 | -0.21 | -0.16 | 0.12 | -0.05 | 0.12 | 0.31 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.30 | -2.33% | 1.54% | 12.2% |
| 2 | -0.86 | -0.18 | -1.52% | 0.96% | 7.6% |
| 5 | -0.65 | -0.03 | -1.13% | 0.82% | 6.5% |
| 10 | -0.40 | 0.18 | -0.67% | 0.72% | 5.7% |
| 20 | -0.44 | 0.12 | -0.68% | 0.62% | 4.9% |
| 40 | -0.35 | 0.18 | -0.50% | 0.51% | 4.1% |
| 60 | -0.04 | 0.45 | -0.05% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.34 | 0.35 | 0.35 | 0.40 | 0.38 | 0.40 | 0.36 | 0.32 | 0.31 | 0.30 | 0.31 | 0.32 | 0.27 | 0.25 | 0.30 | 0.26 | 0.27 | 0.24 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | -0.03 | -0.54 | 0.04 | -0.95 | -0.03 | -0.54 |
| 2023 | 0.16 | 0.92 | 0.46 | -0.64 | -1.65 | 0.92 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -125% of the gross P&L (12% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.76% against 0.65%).
- Against the market: long side 0.96% a year (Sharpe 0.73), short side -0.31% (Sharpe -0.27; positive = its names lagged the market); long share 148%. Raw: long 1.87%, short -1.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.61% | 0.70 | 0.31 |
| mid | 57% | 0.37% | 0.41 | 0.31 |
| high | -50% | -0.33% | -0.39 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.279% | -42.7% | 501 |
| COIN@2021-04-14 | COIN | -0.185% | -28.3% | 379 |
| LOB@2015-07-23 | LOB | 0.182% | 27.9% | 442 |
| ENTA@2013-03-21 | ENTA | 0.144% | 22.1% | 415 |
| UIS@2004-01-02 | UIS | 0.133% | 20.4% | 212 |
| FB@2012-05-18 | META | -0.129% | -19.8% | 501 |
| USM@2004-01-02 | USM | 0.128% | 19.6% | 360 |
| SIVB@2004-01-02 |  | 0.125% | 19.1% | 309 |
| GDRX@2020-09-23 | GDRX | 0.124% | 19.0% | 210 |
| DKNG@2020-04-24 | DKNG | 0.120% | 18.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00196 | 92.9% | 0.1818% | 14.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00204 | 82.5% | 0.1688% | 13.0% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00210 | 69.3% | 0.1453% | 11.2% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00235 | -60.4% | 0.1419% | 10.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00124 | 109.2% | -0.1358% | -10.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00228 | -57.7% | -0.1314% | -10.1% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00235 | -55.0% | 0.1292% | 10.0% |  |
| 2022-03-01 | GDRX@2020-09-23 | GDRX | -0.00332 | -38.9% | 0.1290% | 10.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00165 | 75.9% | -0.1248% | -9.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00197 | 60.7% | -0.1196% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 181%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.35% against -0.54%).
- Against the market: long side -0.63% a year (Sharpe -0.37), short side 0.09% (Sharpe 0.05; positive = its names lagged the market); long share 117%. Raw: long 0.30%, short -0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.19% | -0.17 | 0.25 |
| mid | -22% | 0.12% | 0.10 | 0.31 |
| high | 87% | -0.47% | -0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.442% | 81.5% | 495 |
| NVAX@2004-01-02 | NVAX | -0.340% | 62.7% | 304 |
| ZI@2020-06-04 | ZI | -0.277% | 51.0% | 476 |
| CRNCV@2019-09-16 | CRNC | -0.249% | 45.8% | 125 |
| COIN@2021-04-14 | COIN | -0.242% | 44.5% | 372 |
| SPWRA@2008-09-30 | SPWR | 0.218% | -40.2% | 377 |
| AFRM@2021-01-13 | AFRM | 0.195% | -35.9% | 459 |
| FB@2012-05-18 | META | -0.168% | 31.0% | 495 |
| VCYT@2013-10-30 | VCYT | 0.165% | -30.3% | 499 |
| USM@2004-01-02 | USM | 0.158% | -29.0% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00331 | 92.9% | 0.3072% | -28.5% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00297 | 60.7% | -0.1802% | 16.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00194 | 87.8% | -0.1705% | 15.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00171 | 99.7% | -0.1705% | 15.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00223 | 75.9% | -0.1691% | 15.7% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00292 | -57.7% | -0.1687% | 15.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00331 | 49.9% | 0.1650% | -15.3% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00314 | 52.0% | -0.1634% | 15.1% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00248 | -60.4% | 0.1499% | -13.9% |  |
| 2022-12-15 | NVAX@2004-01-02 | NVAX | 0.00429 | -34.3% | -0.1472% | 13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.43 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **6,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
