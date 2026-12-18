# r2_fl18_accountability_cluster__xs

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only when the firm's 5.02 count in the 63 sessions to t0 beats its own habit (the 504 sessions before, scaled) by at least 1; held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.31** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.31 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.53 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 41% / 70% |
| rank IC (1 session ahead), mean | -0.0160 |
| IC information ratio, annualised | -1.45 |
| IC t-stat (Newey-West, 10 lags) | -2.31 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0171 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.16 |
| Sharpe, net, traded one session later | 1.08 |
| Sharpe, net of the cost model ($100M) | 0.81 |
| annual return, net of 5 bps | 5.22% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.22% / 8.13% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.23 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.86 | 1.04 |
| residual Sharpe after momentum and reversal | 1.31 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.38 |
| rank IC x 100 | -1.60 | -0.37 |
| IC t-stat | -2.31 | -0.86 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.37 |
| Sharpe, gross, best-net half-life | 1.31 | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.16 | 1.15 |
| best-net half-life | 60 | 40 |
| style R² | 0.16 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.31 | **1.31** | 0.09 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.86 | 0.86 | 0.07 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | -0.19 | -0.16 | -0.02 | -0.22 | 0.09 | 0.01 | -0.14 | 0.21 | 0.14 | 0.20 | 0.20 | 0.19 | -0.04 | 0.16 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 0.86 | 3.95% | 0.75% | 5.9% |
| 2 | 0.78 | 0.94 | 4.29% | 0.60% | 4.8% |
| 5 | 0.88 | 1.03 | 4.56% | 0.55% | 4.4% |
| 10 | 0.93 | 1.08 | 4.60% | 0.52% | 4.1% |
| 20 | 1.03 | 1.19 | 4.93% | 0.49% | 3.9% |
| 40 | 1.13 | 1.29 | 5.21% | 0.46% | 3.7% |
| 60 | 1.16 | 1.31 | 5.22% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.60 | -1.57 | -1.51 | -1.45 | -1.36 | -1.31 | -1.40 | -1.40 | -1.36 | -1.33 | -1.22 | -1.14 | -1.18 | -1.18 | -1.25 | -1.23 | -1.18 | -1.10 | -1.15 | -1.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.46 | 2.13 | 1.98 | 0.81 | 0.61 | 2.13 | 1.98 |
| 2023 | -0.72 | 0.37 | 0.22 | 0.92 | 0.76 | 0.37 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.31

- Top 1% of name-days: 122% of the gross P&L (41% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 6.64% against 5.92%).
- Against the market: long side -2.22% a year (Sharpe -0.56), short side 8.13% (Sharpe 1.24; positive = its names lagged the market); long share -37%. Raw: long -1.32%, short 7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 3.01% | 0.97 | 0.38 |
| mid | 42% | 2.47% | 0.87 | 0.38 |
| high | 7% | 0.43% | 0.17 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | 1.323% | 22.3% | 64 |
| CUTR@2004-03-31 | CUTR | 1.301% | 22.0% | 461 |
| SPWRA@2008-09-30 | SPWR | 0.938% | 15.8% | 461 |
| VACQ@2020-11-24 | RKLB | 0.858% | 14.5% | 209 |
| MARA@2014-07-28 | MARA | -0.805% | -13.6% | 481 |
| TGI@2004-01-02 | TGI | -0.714% | -12.1% | 501 |
| MCAC@2020-08-31 | PLBY | 0.663% | 11.2% | 168 |
| ARRY@2020-10-15 | ARRY | -0.652% | -11.0% | 501 |
| APPY@2007-08-28 | RIOT | 0.646% | 10.9% | 421 |
| VIH@2020-11-19 | BKKT | 0.608% | 10.3% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.02914 | 50.3% | -1.4659% | -12.5% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.01387 | 82.0% | -1.1372% | -9.7% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.01686 | 54.1% | -0.9132% | -7.8% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01314 | 60.9% | -0.8005% | -6.8% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.01926 | -36.4% | 0.7014% | 6.0% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.01965 | 32.9% | -0.6468% | -5.5% |  |
| 2022-08-04 | MOTV@2021-02-01 | FRGE | -0.01888 | 33.0% | -0.6225% | -5.3% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | -0.01820 | 32.2% | -0.5857% | -5.0% |  |
| 2023-08-29 | MARA@2014-07-28 | MARA | -0.01954 | 28.8% | -0.5629% | -4.8% |  |
| 2023-07-05 | DWAC@2021-09-30 | DWAC | -0.02918 | 17.2% | -0.5029% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 162% of the gross P&L (49% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 5.49% against 4.95%).
- Against the market: long side -2.89% a year (Sharpe -0.75), short side 7.86% (Sharpe 1.10; positive = its names lagged the market); long share -58%. Raw: long -1.99%, short 6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 5.89% | 1.39 | 0.38 |
| mid | -19% | -0.92% | -0.23 | 0.37 |
| high | -0% | -0.02% | -0.01 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.719% | 34.7% | 461 |
| SPWRA@2008-09-30 | SPWR | 1.342% | 27.1% | 461 |
| ALGM@2020-10-29 | ALGM | -1.243% | -25.1% | 500 |
| MOTV@2021-02-01 | FRGE | 1.214% | 24.5% | 64 |
| APPY@2007-08-28 | RIOT | 1.188% | 24.0% | 421 |
| LPSN@2004-01-02 | LPSN | 1.070% | 21.6% | 314 |
| MARA@2014-07-28 | MARA | -1.053% | -21.3% | 481 |
| PSAC@2020-09-02 | FFIE | 0.992% | 20.1% | 20 |
| TGI@2004-01-02 | TGI | -0.940% | -19.0% | 501 |
| ARQT@2020-01-31 | ARQT | 0.908% | 18.3% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.04168 | -57.7% | 2.4063% | 24.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.03669 | 52.2% | -1.9155% | -19.5% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.02436 | 60.9% | -1.4839% | -15.1% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.02708 | 50.3% | -1.3623% | -13.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.01348 | 82.0% | -1.1051% | -11.2% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.02063 | -44.3% | 0.9142% | 9.3% |  |
| 2023-03-03 | LPSN@2004-01-02 | LPSN | -0.04240 | 19.4% | -0.8234% | -8.4% |  |
| 2023-11-07 | ADTN@2004-01-02 | ADTN | -0.02804 | -26.5% | 0.7422% | 7.5% |  |
| 2023-08-04 | DOCN@2021-03-24 | DOCN | -0.02895 | -24.8% | 0.7175% | 7.3% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.02127 | 32.9% | -0.7003% | -7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.80 | -1.54 | -1.02 |

## Trials

Trials in this window, every evaluation counted: **862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
