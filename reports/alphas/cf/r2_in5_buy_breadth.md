# r2_in5_buy_breadth

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; score NB / sqrt(ROSTER + 1) where NB >= 2, else 0; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.90 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.87 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 23% / 0% |
| rank IC (1 session ahead), mean | 0.0113 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 1.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.24 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.51 | 0.04 |
| residual Sharpe after momentum and reversal | 0.90 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.24 |
| rank IC x 100 | 1.13 | 0.36 |
| IC t-stat | 2.42 | 1.23 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.05 |
| Sharpe, gross, best-net half-life | 0.77 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.27 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.77 | **0.90** | -0.16 | 0.04 | 0.14 |
| unsmoothed (h0) | 0.51 | 0.56 | -0.11 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.05 | -0.14 | -0.07 | 0.02 | 0.09 | -0.33 | -0.09 | -0.07 | -0.05 | 0.27 | 0.27 | 0.13 | 0.30 | -0.06 | 0.27 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.51 | -0.43% | 1.57% | 12.4% |
| 2 | -0.15 | 0.36 | -0.39% | 1.10% | 8.8% |
| 5 | 0.10 | 0.52 | 0.27% | 0.84% | 6.6% |
| 10 | 0.24 | 0.62 | 0.60% | 0.67% | 5.3% |
| 20 | 0.43 | 0.77 | 0.99% | 0.53% | 4.2% |
| 40 | 0.43 | 0.75 | 0.92% | 0.44% | 3.5% |
| 60 | 0.35 | 0.66 | 0.72% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.13 | 1.08 | 1.06 | 1.12 | 1.04 | 1.01 | 0.80 | 0.67 | 0.56 | 0.56 | 0.55 | 0.42 | 0.45 | 0.52 | 0.59 | 0.64 | 0.49 | 0.41 | 0.60 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.53 | 0.86 | 0.51 | 0.84 | 0.16 | 0.86 | 0.51 |
| 2023 | 0.73 | 0.68 | 0.35 | 0.19 | -0.45 | 0.68 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.77

- Top 1% of name-days: 118% of the gross P&L (23% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.92% against 1.77%).
- Against the market: long side 0.15% a year (Sharpe 0.05), short side 1.61% (Sharpe 0.82; positive = its names lagged the market); long share 8%. Raw: long 1.06%, short 0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.16% | -0.12 | 0.38 |
| mid | 69% | 1.23% | 0.91 | 0.33 |
| high | 40% | 0.70% | 0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLWS@2004-01-02 | FLWS | 0.250% | 14.1% | 501 |
| MNDL@2013-06-12 | APPS | -0.216% | -12.2% | 461 |
| IHRT@2019-07-18 | IHRT | -0.206% | -11.6% | 313 |
| GPAC@2015-10-29 | PRPL | -0.200% | -11.3% | 83 |
| RILY@2015-07-16 | RILY | -0.199% | -11.3% | 397 |
| IPOE@2020-11-30 | SOFI | 0.198% | 11.2% | 439 |
| ALGN@2004-01-02 | ALGN | 0.195% | 11.0% | 501 |
| MTDR@2012-02-02 | MTDR | 0.187% | 10.6% | 501 |
| CERE@2020-10-28 | CERE | 0.186% | 10.5% | 312 |
| CTRN@2005-05-18 | CTRN | -0.186% | -10.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00768 | 53.7% | 0.4126% | 11.7% |  |
| 2022-03-07 | BBBY@2004-01-02 | BBBY | 0.00728 | 34.2% | 0.2487% | 7.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00284 | 81.7% | 0.2324% | 6.6% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.00580 | 40.1% | 0.2324% | 6.6% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00533 | -42.9% | -0.2289% | -6.5% |  |
| 2023-05-05 | RILY@2015-07-16 | RILY | 0.00732 | 30.6% | 0.2236% | 6.4% |  |
| 2023-03-27 | VPRT@2005-09-30 | CMPR | 0.00620 | 34.0% | 0.2107% | 6.0% |  |
| 2022-08-03 | IPOE@2020-11-30 | SOFI | 0.00741 | 28.4% | 0.2103% | 6.0% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00542 | 37.5% | 0.2034% | 5.8% |  |
| 2023-02-01 | RPD@2015-07-17 | RPD | 0.00611 | 31.2% | 0.1907% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 104% of the gross P&L (33% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.50% against 1.38%).
- Against the market: long side 0.34% a year (Sharpe 0.09), short side 1.05% (Sharpe 0.46; positive = its names lagged the market); long share 24%. Raw: long 1.31%, short 0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.65% | -0.36 | 0.38 |
| mid | 85% | 1.17% | 0.70 | 0.32 |
| high | 62% | 0.86% | 0.60 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 0.920% | 66.5% | 190 |
| BBIO@2019-06-27 | BBIO | -0.480% | -34.7% | 495 |
| OII@2004-01-02 | OII | 0.430% | 31.1% | 370 |
| CUTR@2004-03-31 | CUTR | -0.387% | -28.0% | 455 |
| IHRT@2019-07-18 | IHRT | -0.383% | -27.7% | 313 |
| CLF@2004-01-02 | CLF | -0.377% | -27.2% | 495 |
| UNFI@2004-01-02 | UNFI | 0.363% | 26.2% | 495 |
| GPAC@2015-10-29 | PRPL | -0.346% | -25.0% | 83 |
| CTRN@2005-05-18 | CTRN | -0.315% | -22.8% | 495 |
| EVA@2015-04-29 | EVA | 0.294% | 21.2% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.01216 | 39.8% | 0.4842% | 17.6% |  |
| 2022-08-05 | BBBY@2004-01-02 | BBBY | 0.01322 | 32.7% | 0.4320% | 15.7% |  |
| 2023-07-27 | JOE@2004-01-02 | JOE | 0.02304 | 18.1% | 0.4178% | 15.2% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01026 | 31.6% | 0.3243% | 11.8% |  |
| 2022-09-22 | PTIE@2004-01-02 | SAVA | 0.00814 | 35.7% | 0.2904% | 10.6% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.00853 | 33.8% | 0.2888% | 10.5% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00652 | -42.9% | -0.2798% | -10.2% |  |
| 2022-09-28 | QTRX@2017-12-07 | QTRX | 0.00940 | 29.2% | 0.2741% | 10.0% |  |
| 2023-01-09 | NSTG@2013-06-26 | NSTG | 0.01042 | 25.9% | 0.2703% | 9.8% |  |
| 2022-10-27 | OII@2004-01-02 | OII | 0.01605 | 16.5% | 0.2644% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.13 | 1.05 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **2,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
