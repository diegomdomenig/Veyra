# r2_fl49_shelf_runup_hazard__u21

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 21 sessions to t-1; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -174% / 38% / -79% |
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -1.04 |
| IC t-stat (Newey-West, 10 lags) | -3.33 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0169 / -3.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 1.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.48 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.48 |
| residual Sharpe after momentum and reversal | 0.50 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.88 |
| rank IC x 100 | -0.78 | -0.09 |
| IC t-stat | -3.33 | -0.57 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.46 |
| Sharpe, gross, best-net half-life | 0.46 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.31 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.46 | **0.50** | -0.19 | 0.08 | 0.05 |
| unsmoothed (h0) | 0.43 | 0.32 | -0.12 | 0.27 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.17 | 0.05 | -0.01 | -0.01 | -0.21 | -0.07 | -0.05 | -0.05 | 0.09 | 0.12 | 0.24 | 0.13 | -0.09 | 0.11 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.43 | -1.22% | 3.22% | 25.6% |
| 2 | 0.02 | 0.35 | 0.10% | 1.39% | 11.1% |
| 5 | 0.13 | 0.38 | 0.60% | 0.92% | 7.3% |
| 10 | 0.25 | 0.46 | 1.04% | 0.68% | 5.4% |
| 20 | 0.27 | 0.46 | 1.05% | 0.52% | 4.1% |
| 40 | 0.19 | 0.38 | 0.68% | 0.44% | 3.5% |
| 60 | 0.11 | 0.30 | 0.40% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | -0.76 | -0.67 | -0.74 | -0.75 | -0.75 | -0.68 | -0.72 | -0.67 | -0.68 | -0.68 | -0.65 | -0.62 | -0.68 | -0.66 | -0.70 | -0.73 | -0.76 | -0.68 | -0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.18 | -0.29 | -0.57 | 1.48 | 0.39 | -0.29 | -0.57 |
| 2013 | -0.74 | -1.03 | -1.33 | -0.24 | -1.33 | -1.03 | -1.33 |
| 2014 | -1.06 | 0.12 | -0.07 | -0.21 | -0.68 | 0.12 | -0.07 |
| 2015 | -0.94 | 1.37 | 1.18 | 2.21 | 1.44 | 1.37 | 1.18 |
| 2016 | -0.21 | 1.71 | 1.46 | 0.80 | 0.00 | 1.71 | 1.46 |
| 2017 | -0.73 | 0.75 | 0.53 | -0.04 | -0.77 | 0.75 | 0.53 |
| 2018 | -0.07 | -0.89 | -1.07 | -0.97 | -1.64 | -0.89 | -1.07 |
| 2019 | -0.72 | 0.60 | 0.45 | -0.20 | -0.70 | 0.60 | 0.45 |
| 2020 | -0.48 | 0.88 | 0.70 | 0.83 | 0.28 | 0.88 | 0.70 |
| 2021 | -1.74 | 0.89 | 0.71 | 1.34 | 0.64 | 0.89 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.46

- Top 1% of name-days: -174% of the gross P&L (38% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.19% against 1.82%).
- Against the market: long side 0.11% a year (Sharpe 0.05), short side 1.70% (Sharpe 0.38; positive = its names lagged the market); long share 6%. Raw: long 7.98%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.69% | 0.48 | 0.50 |
| mid | 10% | 0.19% | 0.07 | 0.29 |
| high | -3% | -0.06% | -0.04 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.268% | -14.7% | 975 |
| PBYI@2012-10-19 | PBYI | -0.208% | -11.4% | 1937 |
| BRY@2018-07-26 | BRY | 0.194% | 10.7% | 27 |
| STRP@2013-08-01 |  | -0.193% | -10.6% | 551 |
| TNDM@2013-11-14 | TNDM | -0.168% | -9.2% | 889 |
| SGRY@2015-10-01 | SGRY | -0.167% | -9.2% | 450 |
| CUBI@2013-05-16 | CUBI | -0.165% | -9.0% | 1457 |
| RUN@2015-08-05 | RUN | -0.160% | -8.8% | 1286 |
| ESPR@2013-06-26 | ESPR | -0.157% | -8.6% | 1748 |
| MRVL@2004-01-02 | MRVL | -0.156% | -8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00823 | 295.4% | -2.4303% | -13.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01124 | 193.5% | -2.1755% | -12.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.02338 | 87.3% | -2.0412% | -11.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01839 | -74.4% | 1.3676% | 7.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.01649 | -63.6% | 1.0494% | 5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00689 | 151.2% | -1.0414% | -5.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01166 | 84.4% | -0.9834% | -5.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.01309 | -73.9% | 0.9672% | 5.3% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.02327 | -40.0% | 0.9307% | 5.1% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.01514 | 59.0% | -0.8927% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -123% of the gross P&L (47% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 3.69% against 2.25%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side 2.21% (Sharpe 0.39; positive = its names lagged the market); long share 1%. Raw: long 7.90%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.04% | 0.46 | 0.50 |
| mid | 22% | 0.50% | 0.14 | 0.28 |
| high | -13% | -0.29% | -0.17 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.442% | -19.6% | 1581 |
| STRP@2013-08-01 |  | -0.442% | -19.6% | 551 |
| PBYI@2012-10-19 | PBYI | -0.365% | -16.2% | 1937 |
| CUDA@2013-11-06 |  | 0.261% | 11.6% | 800 |
| ENPH@2012-03-30 | ENPH | -0.240% | -10.7% | 975 |
| KNDI@2008-03-18 | KNDI | -0.235% | -10.4% | 993 |
| SGRY@2015-10-01 | SGRY | -0.227% | -10.1% | 450 |
| MRVL@2004-01-02 | MRVL | -0.223% | -9.9% | 2517 |
| RUN@2015-08-05 | RUN | -0.220% | -9.8% | 1286 |
| ITEK@2015-02-18 | RCKT | 0.217% | 9.6% | 469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01885 | 295.4% | -5.5697% | -24.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.02019 | 193.5% | -3.9068% | -17.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01731 | 151.2% | -2.6171% | -11.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.02371 | 87.3% | -2.0699% | -9.2% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.02849 | 61.9% | -1.7649% | -7.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02172 | 79.9% | -1.7362% | -7.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.01723 | 81.4% | -1.4016% | -6.2% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.02369 | 53.6% | -1.2701% | -5.6% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.02851 | 38.8% | -1.1062% | -4.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01450 | -74.4% | 1.0780% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.60 | -0.78 |

## Trials

Trials in this window, every evaluation counted: **49,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
