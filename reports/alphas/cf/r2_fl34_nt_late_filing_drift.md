# r2_fl34_nt_late_filing_drift

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.23 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.34 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 41% / 82% |
| rank IC (1 session ahead), mean | -0.0124 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.05 |
| Sharpe, net, traded one session later | 1.01 |
| Sharpe, net of the cost model ($100M) | 0.64 |
| annual return, net of 5 bps | 3.95% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.96% / 6.55% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 0.93 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 0.93 |
| residual Sharpe after momentum and reversal | 1.23 | 1.23 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.01 |
| rank IC x 100 | -1.24 | -0.24 |
| IC t-stat | -1.73 | -0.52 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.38 |
| Sharpe, gross, best-net half-life | 1.24 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.05 | 0.85 |
| best-net half-life | 5 | 2 |
| style R² | 0.20 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.24 | **1.23** | 0.06 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.23 | 1.21 | 0.06 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.22 | -0.08 | -0.07 | -0.25 | 0.06 | -0.02 | -0.21 | 0.18 | 0.08 | 0.08 | 0.27 | 0.13 | -0.02 | 0.20 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.02 | 1.23 | 3.85% | 0.54% | 4.3% |
| 2 | 1.05 | 1.24 | 3.97% | 0.48% | 3.8% |
| 5 | 1.05 | 1.24 | 3.95% | 0.45% | 3.6% |
| 10 | 0.98 | 1.17 | 3.66% | 0.44% | 3.5% |
| 20 | 0.93 | 1.11 | 3.43% | 0.42% | 3.3% |
| 40 | 0.96 | 1.14 | 3.48% | 0.40% | 3.2% |
| 60 | 1.03 | 1.21 | 3.65% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.24 | -1.24 | -1.18 | -1.18 | -1.15 | -1.15 | -1.21 | -1.16 | -1.13 | -1.15 | -1.08 | -1.04 | -1.05 | -1.00 | -1.03 | -0.99 | -0.96 | -0.93 | -0.97 | -1.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.28 | 1.01 | 0.81 | 0.99 | 0.78 | 0.97 | 0.77 |
| 2023 | -0.20 | 1.47 | 1.29 | 1.45 | 1.25 | 1.50 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.24

- Top 1% of name-days: 115% of the gross P&L (41% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 4.97% against 4.69%).
- Against the market: long side -2.10% a year (Sharpe -0.53), short side 6.73% (Sharpe 1.14; positive = its names lagged the market); long share -45%. Raw: long -1.19%, short 5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 2.31% | 0.82 | 0.42 |
| mid | 32% | 1.50% | 0.68 | 0.33 |
| high | 19% | 0.89% | 0.36 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.112% | 23.7% | 461 |
| ACCD@2020-07-02 | ACCD | -0.882% | -18.8% | 501 |
| EGRX@2014-02-12 | EGRX | 0.712% | 15.2% | 501 |
| BLNK@2018-02-14 | BLNK | 0.650% | 13.8% | 419 |
| SPWRA@2008-09-30 | SPWR | 0.617% | 13.2% | 461 |
| ARCT@2017-11-16 | ARCT | 0.606% | 12.9% | 501 |
| ARRY@2020-10-15 | ARRY | -0.595% | -12.7% | 501 |
| MCAC@2020-08-31 | PLBY | 0.586% | 12.5% | 168 |
| FMCI@2018-09-12 | TTCF | 0.572% | 12.2% | 189 |
| GPAC@2015-10-29 | PRPL | 0.476% | 10.1% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01033 | 60.9% | -0.6291% | -6.7% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01144 | 50.3% | -0.5752% | -6.2% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00917 | -57.7% | 0.5291% | 5.7% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.01656 | 31.9% | -0.5289% | -5.7% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.01931 | 26.5% | -0.5123% | -5.5% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.01066 | 47.0% | -0.5012% | -5.4% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.02080 | 23.9% | -0.4970% | -5.3% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00940 | 52.2% | -0.4906% | -5.3% |  |
| 2023-01-10 | ACCD@2020-07-02 | ACCD | -0.01943 | 23.4% | -0.4544% | -4.9% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | -0.01113 | 39.9% | -0.4441% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.23

- Top 1% of name-days: 113% of the gross P&L (41% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 4.93% against 4.64%).
- Against the market: long side -2.07% a year (Sharpe -0.52), short side 6.65% (Sharpe 1.13; positive = its names lagged the market); long share -45%. Raw: long -1.17%, short 5.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 2.14% | 0.76 | 0.42 |
| mid | 40% | 1.83% | 0.83 | 0.33 |
| high | 14% | 0.67% | 0.27 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.087% | 23.4% | 461 |
| ACCD@2020-07-02 | ACCD | -0.855% | -18.4% | 501 |
| BLNK@2018-02-14 | BLNK | 0.697% | 15.0% | 419 |
| EGRX@2014-02-12 | EGRX | 0.691% | 14.9% | 501 |
| SPWRA@2008-09-30 | SPWR | 0.622% | 13.4% | 461 |
| ARRY@2020-10-15 | ARRY | -0.614% | -13.2% | 501 |
| MCAC@2020-08-31 | PLBY | 0.611% | 13.2% | 168 |
| FMCI@2018-09-12 | TTCF | 0.580% | 12.5% | 189 |
| ARCT@2017-11-16 | ARCT | 0.507% | 10.9% | 501 |
| GPAC@2015-10-29 | PRPL | 0.506% | 10.9% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01022 | 60.9% | -0.6226% | -6.7% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01143 | 50.3% | -0.5751% | -6.2% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00923 | -57.7% | 0.5328% | 5.8% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.01631 | 31.9% | -0.5211% | -5.6% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.01932 | 26.5% | -0.5125% | -5.6% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.01065 | 47.0% | -0.5007% | -5.4% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.02082 | 23.9% | -0.4976% | -5.4% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00943 | 52.2% | -0.4925% | -5.3% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00852 | 57.7% | -0.4911% | -5.3% |  |
| 2023-01-10 | ACCD@2020-07-02 | ACCD | -0.02050 | 23.4% | -0.4794% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.49 | -1.06 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **2,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
