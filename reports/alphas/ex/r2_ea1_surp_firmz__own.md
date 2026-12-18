# r2_ea1_surp_firmz__own

EA1 main score only on releases with their own scale (at least 4 previous surprises; no fallback).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 13% / -12% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0044 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.04 |
| residual Sharpe after momentum and reversal | 0.38 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.38 |
| rank IC x 100 | 0.29 | 0.35 |
| IC t-stat | 4.25 | 4.23 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.12 |
| Sharpe, gross, best-net half-life | 0.43 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.38** | 0.14 | -0.04 | 0.19 |
| unsmoothed (h0) | 0.04 | -0.01 | 0.09 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.14 | 0.06 | -0.01 | -0.07 | 0.36 | 0.08 | 0.13 | 0.16 | -0.21 | -0.19 | 0.01 | -0.09 | 0.14 | 0.23 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.04 | -1.84% | 1.69% | 13.4% |
| 2 | -1.12 | -0.15 | -1.52% | 1.10% | 8.8% |
| 5 | -0.86 | -0.09 | -1.09% | 0.76% | 6.0% |
| 10 | -0.57 | 0.03 | -0.72% | 0.54% | 4.3% |
| 20 | -0.30 | 0.18 | -0.40% | 0.42% | 3.3% |
| 40 | -0.04 | 0.35 | -0.06% | 0.35% | 2.8% |
| 60 | 0.07 | 0.43 | 0.10% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.25 | 0.23 | 0.23 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 | 0.26 | 0.24 | 0.22 | 0.21 | 0.21 | 0.21 | 0.19 | 0.18 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | -0.54 | -0.89 | 0.72 | -0.22 | -0.54 | -0.89 |
| 2014 | 0.15 | 1.25 | 0.72 | 0.26 | -1.54 | 1.25 | 0.72 |
| 2015 | 0.69 | 1.65 | 1.26 | 2.29 | 0.98 | 1.65 | 1.26 |
| 2016 | 0.11 | -1.33 | -1.72 | -0.97 | -2.52 | -1.33 | -1.72 |
| 2017 | 0.48 | 0.98 | 0.57 | 1.19 | -0.48 | 0.98 | 0.57 |
| 2018 | 0.32 | 1.14 | 0.70 | -0.57 | -2.18 | 1.14 | 0.70 |
| 2019 | -0.15 | -2.00 | -2.44 | -2.10 | -3.59 | -2.00 | -2.44 |
| 2020 | 0.08 | -0.15 | -0.50 | -1.76 | -2.89 | -0.15 | -0.50 |
| 2021 | 0.75 | 2.94 | 2.63 | 1.61 | 0.31 | 2.94 | 2.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -125% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.63% against 0.64%).
- Against the market: long side 0.76% a year (Sharpe 0.90), short side -0.13% (Sharpe -0.13; positive = its names lagged the market); long share 121%. Raw: long 7.05%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.28% | 0.33 | 0.28 |
| mid | 60% | 0.39% | 0.41 | 0.29 |
| high | -4% | -0.03% | -0.03 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SJM@2004-01-02 | SJM | 0.069% | 10.8% | 2159 |
| ADM@2004-01-02 | ADM | -0.066% | -10.3% | 2159 |
| THO@2004-01-02 | THO | 0.055% | 8.7% | 2156 |
| CMN@2004-01-02 |  | -0.055% | -8.6% | 2032 |
| STMP@2004-01-02 |  | 0.054% | 8.4% | 2078 |
| ESL@2004-01-02 |  | -0.051% | -8.0% | 1464 |
| SGMS@2004-01-02 | SGMS | -0.043% | -6.8% | 2115 |
| ATU@2004-01-02 | EPAC | -0.041% | -6.3% | 2150 |
| TSLA@2010-06-29 | TSLA | -0.039% | -6.1% | 2115 |
| FNSR@2004-01-02 |  | 0.037% | 5.9% | 1581 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07077 | -8.6% | -0.6062% | -9.5% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.05131 | -11.2% | 0.5745% | 9.0% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.07493 | 5.6% | 0.4194% | 6.6% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.13487 | 3.1% | 0.4127% | 6.5% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.05745 | 5.7% | 0.3271% | 5.1% |  |
| 2013-07-15 | NAV@2004-01-02 | NAV | -0.03327 | 9.7% | -0.3229% | -5.0% |  |
| 2013-06-21 | CMN@2004-01-02 | CMN | -0.07465 | 4.1% | -0.3025% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 230.9% | 0.2694% | 4.2% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.15075 | -1.8% | 0.2665% | 4.2% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.08388 | -3.2% | 0.2648% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1142% of the gross P&L (15% of the absolute contributions); top 10 names: -302%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.16% against 0.07%).
- Against the market: long side 0.87% a year (Sharpe 0.64), short side -0.82% (Sharpe -0.56; positive = its names lagged the market); long share 1674%. Raw: long 7.17%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -391% | -0.26% | -0.29 | 0.28 |
| mid | -232% | -0.15% | -0.16 | 0.28 |
| high | 723% | 0.47% | 0.56 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.059% | 90.0% | 1361 |
| AZZ@2004-01-02 | AZZ | -0.057% | -87.3% | 1266 |
| BBBY@2004-01-02 | BBBY | -0.055% | -83.5% | 1313 |
| PKE@2004-01-02 | PKE | -0.053% | -80.3% | 43 |
| CMN@2004-01-02 |  | -0.048% | -73.5% | 1325 |
| TSRO@2012-06-28 | TSRO | -0.045% | -68.4% | 882 |
| HRB@2004-01-02 | HRB | -0.044% | -67.6% | 1383 |
| ZUMZ@2005-05-06 | ZUMZ | 0.044% | 66.8% | 1321 |
| HELE@2004-01-02 | HELE | 0.043% | 66.1% | 1092 |
| RIMM@2004-01-02 | BB | -0.042% | -64.3% | 1028 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.05483 | -11.2% | 0.6139% | 93.6% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.05304 | -8.6% | -0.4544% | -69.3% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.07493 | 5.6% | 0.4194% | 64.0% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.13487 | 3.1% | 0.4127% | 62.9% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06897 | 5.7% | 0.3927% | 59.9% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.02978 | 9.0% | -0.2668% | -40.7% |  |
| 2013-06-25 | NAV@2004-01-02 | NAV | -0.05363 | 5.0% | -0.2659% | -40.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.00895 | 27.8% | -0.2485% | -37.9% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.14028 | -1.8% | 0.2480% | 37.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00511 | 48.1% | 0.2459% | 37.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.28 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **13,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
