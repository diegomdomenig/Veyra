# r2_fl34_nt_late_filing_drift__pre_dn

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only notices after a fall: industry-adjusted return over the 63 sessions before the notice below 0; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.24 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.42 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 158% / 45% / 90% |
| rank IC (1 session ahead), mean | -0.0139 |
| IC information ratio, annualised | -1.19 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0108 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.11 |
| Sharpe, net, traded one session later | 1.10 |
| Sharpe, net of the cost model ($100M) | 0.75 |
| annual return, net of 5 bps | 5.10% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.24% / 8.05% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.98 |
| best-gross half-life | 20 | 5 |
| Sharpe, gross, unsmoothed | 1.13 | 0.95 |
| residual Sharpe after momentum and reversal | 1.24 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.11 |
| rank IC x 100 | -1.39 | -0.30 |
| IC t-stat | -1.99 | -0.73 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.49 |
| Sharpe, gross, best-net half-life | 1.26 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.11 | 0.91 |
| best-net half-life | 20 | 5 |
| style R² | 0.17 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.26 | **1.24** | 0.16 | 0.01 | 0.03 |
| unsmoothed (h0) | 1.13 | 1.12 | 0.15 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.18 | -0.14 | -0.02 | -0.12 | -0.24 | 0.16 | -0.02 | -0.11 | 0.17 | 0.06 | 0.04 | 0.28 | 0.08 | 0.01 | 0.17 | 1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.96 | 1.13 | 4.70% | 0.61% | 4.8% |
| 2 | 1.01 | 1.17 | 4.93% | 0.52% | 4.1% |
| 5 | 1.07 | 1.23 | 5.17% | 0.49% | 3.9% |
| 10 | 1.09 | 1.24 | 5.15% | 0.47% | 3.7% |
| 20 | 1.11 | 1.26 | 5.10% | 0.45% | 3.5% |
| 40 | 1.01 | 1.16 | 4.57% | 0.43% | 3.4% |
| 60 | 1.06 | 1.22 | 4.67% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.39 | -1.39 | -1.29 | -1.24 | -1.22 | -1.21 | -1.29 | -1.27 | -1.23 | -1.22 | -1.15 | -1.10 | -1.09 | -1.06 | -1.11 | -1.06 | -0.99 | -0.94 | -0.99 | -1.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.41 | 1.08 | 0.92 | 1.10 | 0.91 | 1.08 | 0.92 |
| 2023 | -0.36 | 1.43 | 1.29 | 1.17 | 1.01 | 1.43 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.26

- Top 1% of name-days: 158% of the gross P&L (45% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 6.39% against 5.80%).
- Against the market: long side -2.24% a year (Sharpe -0.54), short side 8.05% (Sharpe 1.20; positive = its names lagged the market); long share -39%. Raw: long -1.35%, short 7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.96% | 0.60 | 0.39 |
| mid | 31% | 1.82% | 0.66 | 0.33 |
| high | 35% | 2.01% | 0.64 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.658% | 28.6% | 461 |
| EGRX@2014-02-12 | EGRX | 1.337% | 23.1% | 501 |
| APPY@2007-08-28 | RIOT | 1.228% | 21.2% | 421 |
| ACCD@2020-07-02 | ACCD | -1.068% | -18.4% | 501 |
| BLNK@2018-02-14 | BLNK | 1.031% | 17.8% | 419 |
| SPWRA@2008-09-30 | SPWR | 1.016% | 17.5% | 461 |
| XMTR@2021-06-30 | XMTR | -0.967% | -16.7% | 376 |
| FMCI@2018-09-12 | TTCF | 0.943% | 16.3% | 189 |
| GPAC@2015-10-29 | PRPL | 0.888% | 15.3% | 83 |
| ARRY@2020-10-15 | ARRY | -0.834% | -14.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.02025 | 47.0% | -0.9517% | -8.3% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01818 | 50.3% | -0.9143% | -7.9% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01470 | 60.9% | -0.8956% | -7.8% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.02577 | 31.9% | -0.8231% | -7.1% |  |
| 2022-03-10 | EBIX@2004-01-02 | EBIX | -0.02561 | 31.4% | -0.8039% | -7.0% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | -0.02782 | 25.7% | -0.7151% | -6.2% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | -0.01715 | 39.9% | -0.6843% | -5.9% |  |
| 2022-03-09 | EBIX@2004-01-02 | EBIX | -0.02640 | 25.7% | -0.6786% | -5.9% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.02524 | 26.5% | -0.6695% | -5.8% |  |
| 2023-11-09 | EGRX@2014-02-12 | EGRX | -0.02010 | -30.4% | 0.6104% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 171% of the gross P&L (46% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 6.44% against 5.56%).
- Against the market: long side -2.78% a year (Sharpe -0.63), short side 8.33% (Sharpe 1.17; positive = its names lagged the market); long share -50%. Raw: long -1.89%, short 7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.62% | 0.47 | 0.39 |
| mid | 39% | 2.19% | 0.76 | 0.33 |
| high | 31% | 1.75% | 0.54 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.791% | 32.2% | 461 |
| ACCD@2020-07-02 | ACCD | -1.577% | -28.4% | 501 |
| APPY@2007-08-28 | RIOT | 1.291% | 23.2% | 421 |
| EGRX@2014-02-12 | EGRX | 1.193% | 21.5% | 501 |
| BLNK@2018-02-14 | BLNK | 1.185% | 21.3% | 419 |
| SPWRA@2008-09-30 | SPWR | 1.113% | 20.0% | 461 |
| PTON@2019-09-26 | PTON | -0.983% | -17.7% | 480 |
| FMCI@2018-09-12 | TTCF | 0.891% | 16.0% | 189 |
| GPAC@2015-10-29 | PRPL | 0.876% | 15.8% | 83 |
| MCAC@2020-08-31 | PLBY | 0.856% | 15.4% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.04110 | 26.5% | -1.0903% | -9.9% |  |
| 2023-01-10 | ACCD@2020-07-02 | ACCD | -0.04408 | 23.4% | -1.0308% | -9.3% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01986 | 50.3% | -0.9988% | -9.0% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.01848 | 52.2% | -0.9648% | -8.7% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.02031 | 47.0% | -0.9544% | -8.6% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.01487 | 60.9% | -0.9058% | -8.2% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.03672 | 23.9% | -0.8776% | -7.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.01431 | 57.7% | -0.8249% | -7.5% |  |
| 2023-02-09 | MNDL@2013-06-12 | APPS | -0.03378 | -24.0% | 0.8096% | 7.3% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.02484 | 31.9% | -0.7934% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.50 | -1.32 | -0.85 |

## Trials

Trials in this window, every evaluation counted: **2,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
