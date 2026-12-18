# r2_ow73_activist_track_record__small_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / -0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1433% / 55% / 2016% |
| rank IC (1 session ahead), mean | -0.0076 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 2.5% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / -0.02% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.24 |
| residual Sharpe after momentum and reversal | -0.04 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.09 |
| rank IC x 100 | -0.76 | 0.74 |
| IC t-stat | -0.75 | 0.78 |
| P&L t-stat, gross, unsmoothed | -0.98 | -0.51 |
| Sharpe, gross, best-net half-life | -0.05 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.13 |
| best-net half-life | 40 | 60 |
| style R² | 0.06 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **-0.04** | 0.10 | -0.16 | 0.03 |
| unsmoothed (h0) | -0.57 | -0.59 | 0.12 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.18 | -0.00 | 0.02 | -0.03 | -0.07 | 0.09 | 0.14 | -0.09 | 0.07 | 0.05 | 0.00 | 0.01 | 0.01 | -0.06 | 0.06 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.57 | -3.65% | 0.44% | 3.5% |
| 2 | -1.12 | -1.03 | -6.25% | 0.42% | 3.3% |
| 5 | -1.20 | -1.13 | -6.91% | 0.38% | 3.0% |
| 10 | -0.96 | -0.89 | -5.49% | 0.33% | 2.6% |
| 20 | -0.62 | -0.55 | -3.30% | 0.31% | 2.4% |
| 40 | -0.13 | -0.05 | -0.70% | 0.31% | 2.5% |
| 60 | -0.13 | -0.04 | -0.66% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.76 | -0.89 | -1.17 | -1.15 | -0.37 | -0.61 | 0.06 | -0.55 | -0.11 | 0.26 | 0.89 | -0.05 | 0.39 | 0.61 | 0.47 | 0.11 | -1.07 | -0.55 | -0.62 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.89 | 0.30 | 0.19 | -0.58 | -0.68 | 0.26 | 0.16 |
| 2023 | -0.47 | -0.51 | -0.56 | -0.63 | -0.71 | -0.51 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: 1433% of the gross P&L (55% of the absolute contributions); top 10 names: 2016%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.30% against -0.21%).
- Against the market: long side -0.25% a year (Sharpe -0.09), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 121%. Raw: long -0.53%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -856% | 1.83% | 0.37 | 0.23 |
| mid | 1671% | -3.57% | -0.76 | 0.20 |
| high | -715% | 1.53% | 1.21 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNXC@2020-12-01 | CNXC | -4.117% | 1929.7% | 260 |
| ENV@2010-07-29 | ENV | -2.492% | 1168.0% | 260 |
| LPSN@2004-01-02 | LPSN | 2.426% | -1137.2% | 209 |
| COUP@2014-03-07 | QUOT | -1.245% | 583.5% | 104 |
| VIVO@2004-01-02 | VIVO | 0.927% | -434.5% | 209 |
| NGVT@2016-05-16 | NGVT | -0.586% | 274.7% | 260 |
| PRAA@2004-01-02 | PRAA | 0.476% | -223.3% | 260 |
| SNX@2004-01-02 | SNX | 0.384% | -180.1% | 260 |
| GSHT@2017-03-24 | VRRM | -0.224% | 104.9% | 260 |
| NVRO@2014-11-06 | NVRO | 0.150% | -70.2% | 260 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-14 | CNXC@2020-12-01 | CNXC | -0.43451 | 7.2% | -3.1130% | 734.0% |  |
| 2023-11-02 | CNXC@2020-12-01 | CNXC | -0.42632 | 5.0% | -2.1200% | 499.9% |  |
| 2022-08-09 | LPSN@2004-01-02 | LPSN | -0.08878 | -21.8% | 1.9394% | -457.3% |  |
| 2023-10-27 | CNXC@2020-12-01 | CNXC | -0.42190 | -4.1% | 1.7279% | -407.4% |  |
| 2023-12-04 | CNXC@2020-12-01 | CNXC | -0.45284 | 3.7% | -1.6671% | 393.1% |  |
| 2022-10-25 | LPSN@2004-01-02 | LPSN | -0.08334 | 14.8% | -1.2333% | 290.8% |  |
| 2023-11-03 | CNXC@2020-12-01 | CNXC | -0.42590 | 2.8% | -1.1836% | 279.1% |  |
| 2023-10-20 | CNXC@2020-12-01 | CNXC | -0.42086 | -2.7% | 1.1303% | -266.5% |  |
| 2022-05-09 | LPSN@2004-01-02 | LPSN | -0.08306 | -13.5% | 1.1197% | -264.0% |  |
| 2023-12-19 | CNXC@2020-12-01 | CNXC | -0.27291 | 3.9% | -1.0701% | 252.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 109% of the gross P&L (45% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.58 (return a year -3.19% against -3.16%).
- Against the market: long side -0.51% a year (Sharpe -0.15), short side -2.65% (Sharpe -0.60; positive = its names lagged the market); long share 16%. Raw: long -2.08%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | 0.43% | 0.13 | 0.09 |
| mid | 152% | -4.81% | -0.89 | 0.08 |
| high | -39% | 1.23% | 0.76 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNXC@2020-12-01 | CNXC | -2.120% | 67.2% | 113 |
| ENV@2010-07-29 | ENV | -2.031% | 64.4% | 113 |
| PRAA@2004-01-02 | PRAA | 1.243% | -39.4% | 113 |
| MCFT@2015-07-17 | MCFT | 0.985% | -31.2% | 79 |
| LPSN@2004-01-02 | LPSN | -0.856% | 27.1% | 79 |
| NVRO@2014-11-06 | NVRO | 0.813% | -25.8% | 113 |
| VIVO@2004-01-02 | VIVO | -0.620% | 19.6% | 79 |
| RTP@2020-11-09 | JOBY | -0.109% | 3.5% | 98 |
| RYTM@2017-10-05 | RYTM | -0.083% | 2.6% | 113 |
| RKT@2020-08-06 | RKT | -0.073% | 2.3% | 113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-16 | LPSN@2004-01-02 | LPSN | -0.26545 | 15.8% | -4.1913% | 66.8% |  |
| 2023-11-14 | CNXC@2020-12-01 | CNXC | -0.43612 | 7.2% | -3.1246% | 49.8% |  |
| 2023-11-02 | CNXC@2020-12-01 | CNXC | -0.42668 | 5.0% | -2.1218% | 33.8% |  |
| 2022-05-06 | ENV@2010-07-29 | ENV | 0.21614 | -9.5% | -2.0489% | 32.7% |  |
| 2022-03-29 | LPSN@2004-01-02 | LPSN | -0.26605 | 7.0% | -1.8697% | 29.8% |  |
| 2022-03-14 | LPSN@2004-01-02 | LPSN | -0.26524 | -6.9% | 1.8365% | -29.3% |  |
| 2023-10-27 | CNXC@2020-12-01 | CNXC | -0.42243 | -4.1% | 1.7301% | -27.6% |  |
| 2022-03-09 | LPSN@2004-01-02 | LPSN | -0.19618 | 7.6% | -1.4843% | 23.7% |  |
| 2022-03-11 | LPSN@2004-01-02 | LPSN | -0.26468 | -5.5% | 1.4680% | -23.4% |  |
| 2022-03-08 | LPSN@2004-01-02 | LPSN | -0.19774 | 7.0% | -1.3909% | 22.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | 0.77 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **4,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
