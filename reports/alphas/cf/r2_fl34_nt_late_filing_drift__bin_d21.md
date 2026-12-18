# r2_fl34_nt_late_filing_drift__bin_d21

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-146 .. t-21 (entered 21 sessions after the notice, held 126); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.92 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 39% / 98% |
| rank IC (1 session ahead), mean | -0.0124 |
| IC information ratio, annualised | -1.12 |
| IC t-stat (Newey-West, 10 lags) | -1.83 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 3.12% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.12% / 4.88% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.75 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.68 |
| residual Sharpe after momentum and reversal | 0.92 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.82 |
| rank IC x 100 | -1.24 | -0.06 |
| IC t-stat | -1.83 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.99 |
| Sharpe, gross, best-net half-life | 0.95 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **0.92** | 0.11 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.54 | 0.51 | 0.05 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | -0.16 | -0.11 | -0.10 | -0.28 | 0.12 | -0.06 | -0.22 | 0.20 | 0.09 | 0.14 | 0.27 | 0.19 | -0.04 | 0.22 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.54 | 1.47% | 0.68% | 5.4% |
| 2 | 0.11 | 0.29 | 0.48% | 0.57% | 4.6% |
| 5 | -0.05 | 0.13 | -0.22% | 0.53% | 4.2% |
| 10 | 0.03 | 0.20 | 0.14% | 0.50% | 3.9% |
| 20 | 0.37 | 0.54 | 1.55% | 0.46% | 3.7% |
| 40 | 0.63 | 0.80 | 2.61% | 0.43% | 3.4% |
| 60 | 0.78 | 0.95 | 3.12% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.24 | -1.24 | -1.19 | -1.14 | -1.09 | -1.06 | -1.06 | -0.94 | -0.86 | -0.93 | -0.86 | -0.90 | -0.91 | -0.94 | -0.98 | -0.99 | -1.02 | -1.00 | -1.05 | -1.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.19 | 1.42 | 1.24 | 0.39 | 0.18 | 1.42 | 1.24 |
| 2023 | -0.27 | 0.49 | 0.34 | 0.69 | 0.48 | 0.49 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: 93% of the gross P&L (39% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 4.03% against 3.78%).
- Against the market: long side -1.12% a year (Sharpe -0.33), short side 4.88% (Sharpe 0.87; positive = its names lagged the market); long share -30%. Raw: long -0.23%, short 4.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 2.69% | 0.99 | 0.42 |
| mid | 10% | 0.37% | 0.17 | 0.33 |
| high | 19% | 0.72% | 0.24 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FMCI@2018-09-12 | TTCF | 1.041% | 27.5% | 189 |
| MARA@2014-07-28 | MARA | -0.768% | -20.3% | 481 |
| CUTR@2004-03-31 | CUTR | 0.741% | 19.6% | 461 |
| EGRX@2014-02-12 | EGRX | 0.670% | 17.7% | 501 |
| BLNK@2018-02-14 | BLNK | 0.586% | 15.5% | 419 |
| ARRY@2020-10-15 | ARRY | -0.569% | -15.1% | 501 |
| GPAC@2015-10-29 | PRPL | 0.531% | 14.0% | 83 |
| SPWRA@2008-09-30 | SPWR | 0.503% | 13.3% | 461 |
| MNDL@2013-06-12 | APPS | 0.499% | 13.2% | 461 |
| CLSK@2020-01-24 | CLSK | 0.469% | 12.4% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01549 | 50.3% | -0.7791% | -10.4% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01240 | 60.9% | -0.7555% | -10.0% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.01043 | 47.0% | -0.4900% | -6.5% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.02036 | 23.9% | -0.4865% | -6.5% |  |
| 2023-03-13 | APPY@2007-08-28 | RIOT | -0.02500 | 17.9% | -0.4480% | -6.0% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | -0.01687 | 25.7% | -0.4337% | -5.8% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.01515 | 26.5% | -0.4019% | -5.3% |  |
| 2023-03-23 | APPY@2007-08-28 | RIOT | -0.02365 | 16.9% | -0.4000% | -5.3% |  |
| 2023-08-29 | MARA@2014-07-28 | MARA | -0.01374 | 28.8% | -0.3958% | -5.3% |  |
| 2022-08-09 | CNAC@2017-08-10 | DMTK | -0.01159 | -34.0% | 0.3947% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 214% of the gross P&L (47% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.76% against 2.40%).
- Against the market: long side -2.49% a year (Sharpe -0.63), short side 4.88% (Sharpe 0.78; positive = its names lagged the market); long share -105%. Raw: long -1.60%, short 4.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.98% | 0.60 | 0.42 |
| mid | 11% | 0.25% | 0.09 | 0.32 |
| high | 7% | 0.16% | 0.06 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 1.371% | 57.1% | 421 |
| ARCT@2017-11-16 | ARCT | 1.188% | 49.5% | 501 |
| PTON@2019-09-26 | PTON | -1.032% | -43.0% | 480 |
| TGI@2004-01-02 | TGI | -0.975% | -40.6% | 501 |
| FMCI@2018-09-12 | TTCF | 0.803% | 33.4% | 189 |
| NSSC@2004-02-24 | NSSC | -0.599% | -24.9% | 168 |
| CUTR@2004-03-31 | CUTR | 0.597% | 24.8% | 461 |
| DOCN@2021-03-24 | DOCN | -0.588% | -24.5% | 438 |
| FRHC@2019-10-15 | FRHC | -0.587% | -24.4% | 501 |
| CNAC@2017-08-10 | DMTK | 0.587% | 24.4% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.02206 | 60.9% | -1.3438% | -28.1% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.03484 | 26.5% | -0.9243% | -19.4% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | -0.03207 | 25.7% | -0.8243% | -17.3% |  |
| 2022-02-15 | CLSK@2020-01-24 | CLSK | -0.04360 | 18.6% | -0.8102% | -17.0% |  |
| 2022-01-18 | ARCT@2017-11-16 | ARCT | -0.04195 | -18.7% | 0.7857% | 16.5% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.03281 | 23.9% | -0.7843% | -16.4% |  |
| 2022-01-31 | ARCT@2017-11-16 | ARCT | -0.04456 | 17.2% | -0.7653% | -16.0% |  |
| 2023-11-07 | ADTN@2004-01-02 | ADTN | -0.02629 | -26.5% | 0.6957% | 14.6% |  |
| 2023-11-03 | BILL@2019-12-12 | BILL | -0.02744 | -25.2% | 0.6914% | 14.5% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.01950 | 32.9% | -0.6421% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.48 | -1.12 | -0.69 |

## Trials

Trials in this window, every evaluation counted: **2,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
