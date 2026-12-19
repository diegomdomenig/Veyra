# r2_fc33_accruals_at_filing__lvl

The unadjusted level -acc, held 20 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC33 c).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.60 |
| residual Sharpe after momentum and reversal | 0.67 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.63 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 3.38 | 2.33 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.82 |
| Sharpe, gross, best-net half-life | 0.76 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.67** | 0.10 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.60 | 0.54 | 0.06 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.04 | 0.19 | 0.02 | -0.04 | 0.06 | 0.20 | -0.07 | 0.06 | 0.03 | -0.21 | -0.19 | -0.23 | -0.22 | 0.17 | 0.16 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.60 | -2.06% | 3.50% | 27.8% |
| 2 | -0.68 | 0.30 | -1.64% | 2.10% | 16.7% |
| 5 | -0.60 | 0.25 | -1.11% | 1.32% | 10.5% |
| 10 | -0.26 | 0.46 | -0.39% | 0.83% | 6.6% |
| 20 | 0.00 | 0.58 | 0.01% | 0.59% | 4.7% |
| 40 | 0.27 | 0.74 | 0.43% | 0.48% | 3.8% |
| 60 | 0.35 | 0.76 | 0.58% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.13 | 0.09 | 0.07 | 0.09 | 0.10 | 0.08 | 0.09 | 0.13 | 0.13 | 0.10 | 0.09 | 0.13 | 0.11 | 0.10 | 0.10 | 0.09 | 0.10 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.20 | 0.67 | 0.74 | -0.65 | 1.20 | 0.67 |
| 2013 | 0.30 | -0.55 | -1.12 | 1.92 | 0.15 | -0.55 | -1.12 |
| 2014 | 0.28 | 0.25 | -0.25 | -0.53 | -2.17 | 0.25 | -0.25 |
| 2015 | -0.11 | -0.51 | -1.01 | -1.19 | -2.59 | -0.51 | -1.01 |
| 2016 | 0.18 | 1.61 | 1.15 | -0.21 | -1.49 | 1.61 | 1.15 |
| 2017 | 0.11 | 1.86 | 1.43 | -0.01 | -1.45 | 1.86 | 1.43 |
| 2018 | 0.23 | 2.62 | 2.25 | 0.49 | -0.99 | 2.62 | 2.25 |
| 2019 | 0.17 | 0.44 | -0.02 | 1.41 | 0.14 | 0.44 | -0.02 |
| 2020 | 0.10 | 0.29 | -0.01 | 1.78 | 0.72 | 0.29 | -0.01 |
| 2021 | 0.20 | 0.33 | -0.03 | 1.09 | 0.01 | 0.33 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 6% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.35% against 1.27%).
- Against the market: long side 1.15% a year (Sharpe 0.75), short side 0.14% (Sharpe 0.11; positive = its names lagged the market); long share 89%. Raw: long 9.00%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.34% | 0.38 | 0.34 |
| mid | 54% | 0.69% | 0.73 | 0.34 |
| high | 19% | 0.24% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.144% | -11.4% | 2259 |
| CVNA@2017-04-28 | CVNA | -0.070% | -5.5% | 903 |
| ADPT@2014-06-25 | ADPT | 0.058% | 4.6% | 420 |
| RUN@2015-08-05 | RUN | -0.054% | -4.3% | 1292 |
| OPK@2007-06-13 | OPK | 0.053% | 4.2% | 1265 |
| TSLA@2010-06-29 | TSLA | 0.052% | 4.1% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.051% | 4.1% | 2517 |
| W@2014-10-02 | W | 0.051% | 4.0% | 1543 |
| DXCM@2005-04-14 | DXCM | 0.049% | 3.9% | 2517 |
| IMMU@2004-01-02 |  | 0.049% | 3.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00301 | 134.8% | -0.4052% | -3.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00456 | 85.8% | -0.3915% | -3.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00440 | 68.6% | -0.3016% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00169 | 168.1% | 0.2836% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00300 | 92.7% | -0.2782% | -2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00235 | 103.9% | -0.2442% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2343% | -1.8% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | -0.00579 | 39.4% | -0.2280% | -1.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00235 | 91.1% | -0.2140% | -1.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00248 | 85.3% | -0.2112% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -18% of the gross P&L (23% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.70% against 1.69%).
- Against the market: long side 0.44% a year (Sharpe 0.17), short side 1.25% (Sharpe 0.45; positive = its names lagged the market); long share 26%. Raw: long 8.39%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.03% | 0.59 | 0.32 |
| mid | 1% | 0.02% | 0.01 | 0.32 |
| high | 38% | 0.64% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RECN@2004-01-02 | RGP | -0.143% | -8.5% | 726 |
| ORCL@2004-01-02 | ORCL | -0.137% | -8.1% | 808 |
| PIR@2004-01-02 | PIR | -0.135% | -8.0% | 432 |
| OCZ@2010-04-23 | OCZ | -0.129% | -7.7% | 52 |
| ZUMZ@2005-05-06 | ZUMZ | -0.124% | -7.3% | 798 |
| FRED@2004-01-02 | FRED | 0.120% | 7.1% | 452 |
| BKE@2004-01-02 | BKE | 0.117% | 6.9% | 800 |
| GIII@2004-01-02 | GIII | 0.116% | 6.9% | 771 |
| HELE@2004-01-02 | HELE | -0.115% | -6.8% | 788 |
| MW@2004-01-02 | TLRD | -0.114% | -6.7% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01507 | 81.1% | 1.2215% | 7.2% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.04454 | -26.4% | 1.1746% | 7.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.03327 | 23.0% | -0.7660% | -4.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.03013 | 24.8% | 0.7475% | 4.4% |  |
| 2021-10-19 | TLRY@2018-07-19 | TLRY | -0.04593 | 15.8% | -0.7252% | -4.3% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.04230 | -15.5% | 0.6541% | 3.9% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02413 | 27.1% | 0.6536% | 3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00426 | 151.2% | 0.6437% | 3.8% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.04905 | 11.7% | -0.5747% | -3.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01999 | 27.8% | -0.5554% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **80,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
