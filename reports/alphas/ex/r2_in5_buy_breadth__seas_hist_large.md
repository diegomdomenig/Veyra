# r2_in5_buy_breadth__seas_hist_large

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0; W = 30 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 16% / -180% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.25 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.21 |
| residual Sharpe after momentum and reversal | 0.29 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.28 |
| rank IC x 100 | 0.27 | 0.29 |
| IC t-stat | 2.17 | 2.14 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.71 |
| Sharpe, gross, best-net half-life | 0.25 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.29** | 0.03 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.15 | 0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.03 | 0.10 | 0.18 | -0.12 | -0.07 | 0.08 | 0.13 | 0.23 | -0.02 | -0.17 | -0.22 | -0.16 | -0.27 | 0.14 | 0.20 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.24 | -1.37% | 1.51% | 12.0% |
| 2 | -0.58 | 0.24 | -0.91% | 1.05% | 8.3% |
| 5 | -0.47 | 0.24 | -0.72% | 0.83% | 6.6% |
| 10 | -0.37 | 0.24 | -0.56% | 0.67% | 5.3% |
| 20 | -0.28 | 0.24 | -0.41% | 0.52% | 4.1% |
| 40 | -0.18 | 0.25 | -0.28% | 0.41% | 3.2% |
| 60 | -0.14 | 0.25 | -0.22% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.24 | 0.22 | 0.22 | 0.21 | 0.23 | 0.23 | 0.23 | 0.24 | 0.21 | 0.23 | 0.21 | 0.22 | 0.23 | 0.24 | 0.22 | 0.22 | 0.22 | 0.23 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -1.63 | -2.11 | -0.59 | -1.87 | -1.63 | -2.11 |
| 2013 | 0.08 | -0.48 | -0.99 | 0.03 | -1.32 | -0.48 | -0.99 |
| 2014 | 0.91 | 1.59 | 1.21 | 1.37 | 0.25 | 1.59 | 1.21 |
| 2015 | 0.01 | -0.42 | -0.91 | 0.31 | -0.84 | -0.42 | -0.91 |
| 2016 | -0.38 | 0.27 | -0.14 | 0.03 | -1.03 | 0.27 | -0.14 |
| 2017 | 0.54 | 2.14 | 1.64 | -0.04 | -1.32 | 2.14 | 1.64 |
| 2018 | 0.21 | 0.56 | 0.10 | 1.16 | -0.01 | 0.56 | 0.10 |
| 2019 | 0.30 | -0.51 | -1.00 | -0.75 | -1.97 | -0.51 | -1.00 |
| 2020 | 0.59 | 0.46 | 0.17 | 0.71 | -0.16 | 0.46 | 0.17 |
| 2021 | 0.19 | 0.17 | -0.14 | -0.05 | -0.90 | 0.17 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -115% of the gross P&L (16% of the absolute contributions); top 10 names: -180%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.39%).
- Against the market: long side 0.26% a year (Sharpe 0.16), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 70%. Raw: long 8.12%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.07% | -0.64 | 0.01 |
| mid | 74% | 0.29% | 0.28 | 0.34 |
| high | 43% | 0.17% | 0.13 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.118% | -30.3% | 907 |
| TSLA@2010-06-29 | TSLA | -0.079% | -20.3% | 2517 |
| X@2004-01-02 | X | -0.076% | -19.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.065% | -16.8% | 1069 |
| EQT@2004-01-02 | EQT | -0.065% | -16.7% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.064% | -16.5% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.063% | -16.3% | 653 |
| ERI@2014-09-22 | CZR | -0.060% | -15.4% | 877 |
| PAYC@2014-04-15 | PAYC | -0.059% | -15.2% | 1554 |
| TWTR@2013-11-07 | TWTR | -0.052% | -13.4% | 1802 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00150 | 295.4% | 0.4443% | 11.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00303 | 140.1% | -0.4242% | -11.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00294 | 97.6% | -0.2871% | -7.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00453 | 62.5% | -0.2831% | -7.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00375 | 68.6% | -0.2570% | -6.6% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00489 | 47.5% | -0.2322% | -6.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00385 | 57.2% | -0.2203% | -5.7% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | -0.00476 | -45.4% | 0.2162% | 5.6% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | -0.00617 | 31.4% | -0.1940% | -5.0% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.00518 | 37.3% | -0.1932% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -260% of the gross P&L (17% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.41% against 0.39%).
- Against the market: long side -0.12% a year (Sharpe -0.07), short side 0.54% (Sharpe 0.25; positive = its names lagged the market); long share -29%. Raw: long 7.73%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -18% | -0.07% | -0.06 | 0.33 |
| high | 118% | 0.46% | 0.34 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GEB@2004-01-02 | INO | -0.094% | -24.2% | 348 |
| CREE@2004-01-02 | WOLF | -0.089% | -23.0% | 2413 |
| VRX@2004-01-02 | BHC | 0.082% | 21.2% | 2517 |
| APA@2004-01-02 | APA | 0.077% | 20.0% | 2495 |
| NVAX@2004-01-02 | NVAX | -0.072% | -18.7% | 906 |
| FTI@2004-01-02 | FTI | 0.071% | 18.4% | 2446 |
| TIF@2004-01-02 |  | -0.064% | -16.6% | 2285 |
| PTIE@2004-01-02 | SAVA | -0.063% | -16.1% | 189 |
| CFG@2014-09-24 | CFG | -0.061% | -15.8% | 1573 |
| LKQX@2004-01-02 | LKQ | -0.058% | -14.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00109 | 295.4% | 0.3229% | 8.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.00657 | 49.0% | -0.3218% | -8.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00648 | 47.5% | -0.3081% | -8.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00474 | 62.5% | -0.2967% | -7.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00304 | 97.6% | -0.2963% | -7.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00204 | 140.1% | -0.2858% | -7.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00620 | -44.4% | 0.2755% | 7.1% |  |
| 2019-10-28 | TIF@2004-01-02 | TIF | -0.00869 | 31.6% | -0.2748% | -7.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00396 | 68.6% | -0.2717% | -7.0% |  |
| 2021-02-01 | GEB@2004-01-02 | INO | -0.00805 | 33.0% | -0.2658% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **33,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
