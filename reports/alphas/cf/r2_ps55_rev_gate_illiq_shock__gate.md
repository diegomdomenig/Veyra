# r2_ps55_rev_gate_illiq_shock__gate

The gate term alone: -Z_3 * I (the thesis's test).

Family PS, catalogue idea PS55; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.03 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 72% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -2.42 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 14.5% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.38 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.38 |
| residual Sharpe after momentum and reversal | 0.34 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.46 |
| rank IC x 100 | 0.07 | 0.12 |
| IC t-stat | 0.79 | 1.10 |
| P&L t-stat, gross, unsmoothed | -0.16 | 0.61 |
| Sharpe, gross, best-net half-life | 0.34 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.78 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.34 | **0.34** | 0.09 | -0.09 | 0.12 |
| unsmoothed (h0) | -0.10 | -0.09 | 0.01 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.09 | 0.18 | 0.01 | 0.15 | -0.03 | 0.24 | 0.20 | -0.04 | 0.03 | -0.12 | -0.30 | -0.24 | -0.32 | 0.05 | 0.26 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.05 | -0.10 | -11.43% | 11.04% | 87.7% |
| 2 | -4.67 | 0.07 | -6.74% | 6.58% | 52.3% |
| 5 | -3.36 | -0.18 | -5.05% | 4.53% | 36.0% |
| 10 | -2.50 | -0.20 | -3.89% | 3.33% | 26.4% |
| 20 | -1.59 | 0.03 | -2.64% | 2.44% | 19.4% |
| 40 | -0.79 | 0.34 | -1.45% | 1.83% | 14.5% |
| 60 | -0.86 | 0.19 | -1.50% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.14 | 0.09 | -0.04 | -0.08 | -0.02 | -0.12 | -0.03 | -0.00 | 0.04 | 0.13 | 0.04 | -0.14 | -0.04 | -0.18 | -0.01 | -0.08 | 0.08 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.06 | -1.00 | -2.17 | 0.38 | -8.25 | -1.00 | -2.17 |
| 2023 | 0.09 | 1.64 | 0.53 | -0.63 | -9.92 | 1.64 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.34

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.62%).
- Against the market: long side 0.40% a year (Sharpe 0.30), short side 0.31% (Sharpe 0.35; positive = its names lagged the market); long share 56%. Raw: long 1.23%, short -0.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 0.91% | 0.73 | 0.34 |
| mid | -8% | -0.05% | -0.05 | 0.34 |
| high | -38% | -0.24% | -0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.541% | 86.6% | 210 |
| COIN@2021-04-14 | COIN | -0.179% | -28.7% | 438 |
| PSAC@2020-09-02 | FFIE | 0.179% | 28.7% | 20 |
| PRVB@2018-07-24 |  | 0.134% | 21.4% | 81 |
| HYFM@2020-12-10 | HYFM | -0.131% | -21.0% | 125 |
| SKYW@2004-01-02 | SKYW | 0.115% | 18.5% | 501 |
| MAXR@2017-10-10 |  | -0.105% | -16.9% | 355 |
| MGNX@2013-10-10 | MGNX | -0.103% | -16.5% | 104 |
| CHPT@2021-03-01 | CHPT | -0.102% | -16.3% | 399 |
| RSVA@2021-01-05 | ENVX | 0.100% | 16.0% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00717 | 135.8% | 0.9735% | 78.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00109 | 259.7% | 0.2842% | 22.9% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00591 | 32.0% | -0.1889% | -15.2% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00592 | -27.9% | 0.1651% | 13.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00119 | 124.8% | -0.1485% | -12.0% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00207 | -54.4% | 0.1126% | 9.1% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.00432 | -23.7% | 0.1024% | 8.3% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00228 | -44.3% | 0.1012% | 8.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00055 | 165.7% | 0.0916% | 7.4% |  |
| 2022-07-07 | CTIC@2004-01-02 | CTIC | 0.00451 | 18.3% | 0.0828% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 851% of the gross P&L (10% of the absolute contributions); top 10 names: -225%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.13%).
- Against the market: long side 0.32% a year (Sharpe 0.44), short side -0.43% (Sharpe -0.55; positive = its names lagged the market); long share -280%. Raw: long 1.24%, short -1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | -0.04% | -0.05 | 0.34 |
| mid | -205% | 0.27% | 0.37 | 0.33 |
| high | 274% | -0.36% | -0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.101% | -76.6% | 501 |
| U@2020-09-18 | U | -0.099% | 75.7% | 501 |
| SBGI@2004-01-02 | SBGI | -0.084% | 64.0% | 501 |
| GMHI@2019-03-25 | LAZR | 0.080% | -60.7% | 400 |
| QTRX@2017-12-07 | QTRX | -0.079% | 60.0% | 501 |
| NOVA@2019-07-25 | NOVA | 0.078% | -59.6% | 501 |
| APPY@2007-08-28 | RIOT | 0.077% | -59.0% | 421 |
| TREE@2008-08-21 | TREE | 0.077% | -58.5% | 501 |
| SHLS@2021-01-27 | SHLS | 0.073% | -55.7% | 480 |
| BMEA@2021-04-16 | BMEA | 0.072% | -55.0% | 146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00099 | 135.8% | 0.1345% | -51.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00050 | 259.7% | 0.1305% | -50.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00105 | 81.7% | -0.0858% | 32.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00068 | 118.4% | -0.0803% | 30.7% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00083 | 92.9% | 0.0772% | -29.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00076 | 87.5% | -0.0662% | 25.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00095 | 67.7% | 0.0646% | -24.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00090 | -67.2% | -0.0607% | 23.2% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00097 | -61.8% | 0.0598% | -22.9% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00108 | -55.0% | 0.0595% | -22.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.14 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **4,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
