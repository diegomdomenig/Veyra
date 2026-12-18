# r2_ow73_activist_track_record__both

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; first 13Ds and OW70-style increases.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.11 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.10 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 190% / 55% / 539% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.47% / 1.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.15 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.07 | -0.21 |
| residual Sharpe after momentum and reversal | -0.11 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.20 |
| rank IC x 100 | 0.07 | -0.00 |
| IC t-stat | 0.42 | -0.02 |
| P&L t-stat, gross, unsmoothed | -0.23 | -0.68 |
| Sharpe, gross, best-net half-life | -0.06 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.06 | **-0.11** | 0.06 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.07 | -0.12 | 0.09 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.04 | -0.02 | 0.01 | 0.02 | 0.07 | -0.01 | 0.02 | 0.02 | -0.01 | 0.03 | -0.00 | 0.01 | 0.00 | 0.01 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | -0.07 | -1.27% | 0.69% | 5.5% |
| 2 | -0.25 | -0.07 | -1.11% | 0.55% | 4.4% |
| 5 | -0.25 | -0.07 | -1.08% | 0.50% | 4.0% |
| 10 | -0.22 | -0.06 | -0.98% | 0.47% | 3.7% |
| 20 | -0.22 | -0.06 | -0.93% | 0.43% | 3.4% |
| 40 | -0.28 | -0.11 | -1.11% | 0.40% | 3.2% |
| 60 | -0.31 | -0.14 | -1.17% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.04 | 0.02 | 0.02 | 0.06 | 0.01 | 0.03 | 0.00 | 0.02 | -0.00 | -0.00 | -0.00 | 0.02 | 0.01 | 0.03 | 0.00 | -0.02 | -0.04 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.70 | 1.51 | 1.43 | 1.18 | 1.70 | 1.51 |
| 2013 | 0.30 | -2.21 | -2.39 | -2.06 | -2.32 | -2.21 | -2.39 |
| 2014 | -0.01 | 1.00 | 0.81 | 0.73 | 0.46 | 1.00 | 0.81 |
| 2015 | -0.72 | 0.17 | 0.01 | 0.33 | 0.11 | 0.17 | 0.01 |
| 2016 | -0.25 | 0.50 | 0.35 | 0.35 | 0.15 | 0.50 | 0.35 |
| 2017 | -0.37 | 0.14 | -0.02 | 0.56 | 0.34 | 0.14 | -0.02 |
| 2018 | 0.37 | -0.65 | -0.81 | -0.79 | -1.02 | -0.65 | -0.81 |
| 2019 | 0.92 | 0.70 | 0.55 | 0.18 | -0.03 | 0.70 | 0.55 |
| 2020 | -0.53 | -1.15 | -1.30 | -1.16 | -1.33 | -1.15 | -1.30 |
| 2021 | 0.69 | -0.27 | -0.42 | 0.17 | -0.04 | -0.27 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.06

- Top 1% of name-days: 190% of the gross P&L (55% of the absolute contributions); top 10 names: 539%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.41% against -0.25%).
- Against the market: long side -1.47% a year (Sharpe -0.43), short side 1.18% (Sharpe 0.36; positive = its names lagged the market); long share 508%. Raw: long 6.36%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 335% | -0.83% | -0.29 | 0.30 |
| mid | -394% | 0.97% | 0.32 | 0.37 |
| high | 159% | -0.39% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.425% | 171.8% | 2331 |
| NNBR@2004-02-06 | NNBR | -0.416% | 167.9% | 1153 |
| TEN@2004-01-02 | TEN | 0.397% | -160.3% | 2181 |
| DBD@2004-01-02 | DBD | 0.354% | -143.0% | 1932 |
| PLAY@2014-10-10 | PLAY | -0.337% | 136.2% | 1574 |
| AEGR@2010-10-22 | AEGR | -0.314% | 126.7% | 817 |
| AMHC@2004-01-02 | TVTY | -0.303% | 122.3% | 2517 |
| HLF@2004-12-16 | HLF | -0.297% | 120.2% | 2517 |
| CNDTw@2016-12-13 | CNDT | 0.254% | -102.6% | 544 |
| GMS@2016-05-26 | GMS | -0.246% | 99.2% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.02475 | 71.6% | 1.7716% | -71.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02745 | -51.5% | 1.4126% | -57.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02854 | -41.2% | 1.1759% | -47.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.02510 | 46.8% | 1.1747% | -47.5% |  |
| 2020-12-09 | CATM@2007-12-11 | CATM | -0.03567 | 31.9% | -1.1360% | 46.0% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | 0.03094 | -35.9% | -1.1100% | 44.9% |  |
| 2019-05-09 | CNDTw@2016-12-13 | CNDT | -0.02494 | -38.8% | 0.9678% | -39.1% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.02784 | -34.7% | -0.9656% | 39.1% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | -0.02429 | -39.7% | 0.9646% | -39.0% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | -0.02493 | 38.2% | -0.9523% | 38.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 110% of the gross P&L (58% of the absolute contributions); top 10 names: 501%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.51% against -0.32%).
- Against the market: long side -1.34% a year (Sharpe -0.37), short side 0.97% (Sharpe 0.28; positive = its names lagged the market); long share 363%. Raw: long 6.51%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 169% | -0.55% | -0.18 | 0.30 |
| mid | -163% | 0.53% | 0.17 | 0.37 |
| high | 94% | -0.30% | -0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | -0.606% | 187.7% | 2517 |
| PLAY@2014-10-10 | PLAY | -0.477% | 147.6% | 1574 |
| TEN@2004-01-02 | TEN | 0.416% | -128.8% | 2181 |
| NNBR@2004-02-06 | NNBR | -0.341% | 105.5% | 1153 |
| SPWRA@2008-09-30 | SPWR | -0.333% | 103.1% | 2331 |
| AEGR@2010-10-22 | AEGR | -0.305% | 94.6% | 817 |
| DBD@2004-01-02 | DBD | 0.293% | -90.9% | 1932 |
| OMAM@2014-10-09 | BSIG | -0.264% | 81.8% | 1090 |
| GMS@2016-05-26 | GMS | -0.249% | 77.2% | 1090 |
| CNDTw@2016-12-13 | CNDT | 0.249% | -77.0% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.02168 | 71.6% | 1.5515% | -48.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.03277 | 46.8% | 1.5335% | -47.5% |  |
| 2020-11-09 | PLAY@2014-10-10 | PLAY | -0.04444 | 33.3% | -1.4799% | 45.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02664 | -51.5% | 1.3710% | -42.5% |  |
| 2020-12-09 | CATM@2007-12-11 | CATM | -0.03530 | 31.9% | -1.1244% | 34.9% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02689 | -41.2% | 1.1080% | -34.3% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.02299 | -45.5% | -1.0458% | 32.4% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | 0.02777 | -35.9% | -0.9961% | 30.9% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.02281 | 43.3% | 0.9882% | -30.6% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | -0.02477 | -39.7% | 0.9838% | -30.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.05 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **65,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
