# r2_in5_buy_breadth__seas_large

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; W = 30 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 17% / -120% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.45 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.04 | 0.10 |
| residual Sharpe after momentum and reversal | 0.49 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.50 |
| rank IC x 100 | 0.26 | 0.27 |
| IC t-stat | 2.53 | 2.19 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.35 |
| Sharpe, gross, best-net half-life | 0.34 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.49** | -0.10 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.04 | -0.04 | -0.03 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.11 | -0.04 | 0.10 | -0.07 | -0.10 | -0.25 | 0.05 | 0.01 | -0.07 | 0.07 | 0.01 | 0.07 | -0.00 | -0.04 | 0.12 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.04 | -1.86% | 1.69% | 13.4% |
| 2 | -0.76 | 0.07 | -1.30% | 1.17% | 9.3% |
| 5 | -0.55 | 0.16 | -0.91% | 0.93% | 7.4% |
| 10 | -0.37 | 0.25 | -0.59% | 0.73% | 5.8% |
| 20 | -0.24 | 0.29 | -0.37% | 0.57% | 4.5% |
| 40 | -0.13 | 0.32 | -0.20% | 0.44% | 3.5% |
| 60 | -0.07 | 0.34 | -0.11% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.27 | 0.30 | 0.25 | 0.21 | 0.23 | 0.23 | 0.26 | 0.26 | 0.24 | 0.29 | 0.28 | 0.30 | 0.29 | 0.32 | 0.27 | 0.24 | 0.22 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -2.18 | -2.65 | -1.02 | -2.33 | -2.18 | -2.65 |
| 2013 | 0.19 | 0.24 | -0.27 | 0.47 | -1.03 | 0.24 | -0.27 |
| 2014 | 1.04 | 2.01 | 1.60 | 0.75 | -0.46 | 2.01 | 1.60 |
| 2015 | -0.07 | -0.91 | -1.36 | -0.12 | -1.25 | -0.91 | -1.36 |
| 2016 | -0.36 | 1.25 | 0.85 | 0.50 | -0.67 | 1.25 | 0.85 |
| 2017 | 0.48 | 2.83 | 2.27 | 0.03 | -1.38 | 2.83 | 2.27 |
| 2018 | 0.35 | -0.16 | -0.64 | 1.55 | 0.25 | -0.16 | -0.64 |
| 2019 | 0.29 | 0.48 | 0.00 | -0.64 | -1.93 | 0.48 | 0.00 |
| 2020 | 0.48 | 0.03 | -0.29 | -0.74 | -1.45 | 0.03 | -0.29 |
| 2021 | 0.06 | 0.20 | -0.13 | 0.28 | -0.68 | 0.20 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: 33% of the gross P&L (17% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.61% against 0.53%).
- Against the market: long side 0.35% a year (Sharpe 0.21), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 70%. Raw: long 8.22%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.06% | -0.49 | 0.01 |
| mid | 121% | 0.64% | 0.54 | 0.34 |
| high | -9% | -0.05% | -0.04 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.131% | -24.7% | 907 |
| EQT@2004-01-02 | EQT | -0.103% | -19.5% | 2517 |
| X@2004-01-02 | X | -0.082% | -15.5% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.073% | 13.9% | 335 |
| ERI@2014-09-22 | CZR | -0.071% | -13.5% | 877 |
| TTD@2016-09-21 | TTD | -0.069% | -13.1% | 1069 |
| RRC@2004-01-02 | RRC | -0.066% | -12.5% | 2329 |
| FCEL@2004-01-02 | FCEL | -0.065% | -12.4% | 272 |
| TWTR@2013-11-07 | TWTR | -0.061% | -11.5% | 1802 |
| OAS@2010-06-17 | OAS | -0.059% | -11.2% | 1907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00309 | 140.1% | -0.4331% | -8.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3180% | 6.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00408 | 68.6% | -0.2799% | -5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00270 | 97.6% | -0.2634% | -5.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00417 | 62.5% | -0.2606% | -4.9% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00431 | 57.2% | -0.2464% | -4.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00370 | 62.1% | 0.2301% | 4.4% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | -0.00492 | -45.4% | 0.2231% | 4.2% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.00550 | 37.3% | -0.2054% | -3.9% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00371 | -54.9% | 0.2036% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -403% of the gross P&L (18% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.11% against 0.08%).
- Against the market: long side -0.35% a year (Sharpe -0.18), short side 0.44% (Sharpe 0.22; positive = its names lagged the market); long share -378%. Raw: long 7.52%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -278% | -0.22% | -0.17 | 0.33 |
| high | 378% | 0.29% | 0.21 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.125% | 162.3% | 2517 |
| APA@2004-01-02 | APA | 0.081% | 104.7% | 2495 |
| WFT@2004-01-02 | WFT | 0.077% | 100.3% | 1319 |
| GMCR@2004-01-02 |  | -0.074% | -96.3% | 1068 |
| EQT@2004-01-02 | EQT | -0.071% | -91.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.068% | -88.2% | 906 |
| FTI@2004-01-02 | FTI | 0.067% | 86.8% | 2446 |
| GEB@2004-01-02 | INO | -0.066% | -85.6% | 348 |
| FCBP@2004-01-02 | PACW | -0.066% | -85.2% | 1391 |
| PAYC@2014-04-15 | PAYC | -0.065% | -84.2% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.00626 | 49.0% | -0.3063% | -39.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00209 | 140.1% | -0.2935% | -38.0% |  |
| 2019-10-28 | TIF@2004-01-02 | TIF | -0.00925 | 31.6% | -0.2924% | -37.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00290 | 97.6% | -0.2828% | -36.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00395 | 68.6% | -0.2712% | -35.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2466% | 32.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00363 | 67.6% | 0.2452% | 31.8% |  |
| 2021-02-01 | GEB@2004-01-02 | INO | -0.00737 | 33.0% | -0.2435% | -31.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2416% | 31.3% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00490 | -47.5% | 0.2324% | 30.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **32,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
