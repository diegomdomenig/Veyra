# r2_fc8_profit_trend__xyoy

The main slope minus its cross-sectional fit on the rank of the latest year-on-year change: what the other three quarters' changes add.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.58** |
| Sharpe, gross, unsmoothed | -0.66 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.48 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.60 / -0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 13% / 10% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -1.44 |
| IC t-stat (Newey-West, 10 lags) | -4.28 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -4.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -1.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.58 | -0.67 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.66 | -0.87 |
| residual Sharpe after momentum and reversal | -0.48 | -0.71 |
| Sharpe, gross, returns clipped at ±30% | -0.60 | -0.71 |
| rank IC x 100 | -0.41 | -0.48 |
| IC t-stat | -4.28 | -4.58 |
| P&L t-stat, gross, unsmoothed | -2.03 | -2.70 |
| Sharpe, gross, best-net half-life | -0.60 | -0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.96 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.58 | **-0.48** | -0.17 | 0.01 | 0.17 |
| unsmoothed (h0) | -0.66 | -0.57 | -0.14 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.08 | 0.00 | 0.02 | 0.07 | -0.36 | 0.00 | -0.10 | -0.14 | 0.18 | 0.15 | 0.10 | 0.09 | -0.15 | 0.17 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.66 | -2.02% | 0.63% | 5.0% |
| 2 | -1.13 | -0.66 | -2.00% | 0.58% | 4.6% |
| 5 | -1.14 | -0.72 | -2.03% | 0.50% | 4.0% |
| 10 | -1.01 | -0.62 | -1.82% | 0.45% | 3.6% |
| 20 | -0.93 | -0.58 | -1.71% | 0.40% | 3.2% |
| 40 | -0.93 | -0.60 | -1.74% | 0.36% | 2.9% |
| 60 | -0.92 | -0.60 | -1.72% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.42 | -0.41 | -0.43 | -0.43 | -0.43 | -0.41 | -0.44 | -0.44 | -0.40 | -0.40 | -0.38 | -0.36 | -0.33 | -0.33 | -0.31 | -0.31 | -0.28 | -0.28 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.53 | -2.42 | -2.75 | -2.68 | -3.09 | -2.17 | -2.50 |
| 2013 | -0.34 | -0.89 | -1.31 | -0.72 | -1.26 | -0.94 | -1.34 |
| 2014 | 0.38 | 0.31 | -0.23 | 1.39 | 0.60 | -0.28 | -0.71 |
| 2015 | -0.58 | -0.45 | -0.85 | -0.78 | -1.36 | -0.32 | -0.67 |
| 2016 | 0.25 | 0.49 | 0.11 | 1.16 | 0.53 | -0.23 | -0.57 |
| 2017 | -1.03 | -1.59 | -1.93 | -2.52 | -2.97 | -1.21 | -1.49 |
| 2018 | -0.24 | 0.49 | 0.10 | -0.10 | -0.67 | -0.01 | -0.39 |
| 2019 | -0.11 | 0.45 | 0.07 | -0.30 | -0.81 | 0.85 | 0.49 |
| 2020 | -0.60 | -1.04 | -1.29 | -0.87 | -1.22 | -0.85 | -1.09 |
| 2021 | -0.35 | -0.39 | -0.74 | -0.15 | -0.66 | -0.47 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.58

- Top 1% of name-days: -33% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -1.06% against -1.06%).
- Against the market: long side 0.49% a year (Sharpe 0.31), short side -1.55% (Sharpe -0.86; positive = its names lagged the market); long share -47%. Raw: long 8.36%, short -9.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.29% | -0.29 | 0.31 |
| mid | 19% | -0.20% | -0.21 | 0.32 |
| high | 54% | -0.57% | -0.59 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.143% | -13.5% | 2285 |
| NAV@2004-01-02 |  | 0.065% | -6.1% | 2167 |
| FLGT@2016-09-29 | FLGT | 0.063% | -6.0% | 442 |
| WTW@2004-01-02 | WW | -0.060% | 5.6% | 2257 |
| MU@2004-01-02 | MU | -0.055% | 5.2% | 2308 |
| HUBS@2014-10-09 | HUBS | -0.055% | 5.2% | 1298 |
| LL@2007-11-09 | LL | -0.053% | 5.0% | 1683 |
| LGND@2004-01-02 | LGND | -0.052% | 4.9% | 1665 |
| NIHD@2004-01-02 | NIHD | -0.050% | 4.7% | 383 |
| SCSS@2004-01-02 | SNBR | -0.049% | 4.7% | 2122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00254 | 134.8% | 0.3425% | -3.2% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00630 | 51.7% | -0.3255% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00170 | 172.2% | -0.2921% | 2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00252 | 103.9% | 0.2623% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2439% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00187 | 130.0% | 0.2438% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00256 | 92.7% | 0.2371% | -2.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00319 | 61.9% | -0.1971% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00115 | 170.8% | -0.1963% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00222 | 85.3% | 0.1894% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.66

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -1.19% against -1.14%).
- Against the market: long side 0.38% a year (Sharpe 0.24), short side -1.53% (Sharpe -0.89; positive = its names lagged the market); long share -34%. Raw: long 8.25%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.42% | -0.45 | 0.31 |
| mid | 13% | -0.15% | -0.16 | 0.32 |
| high | 50% | -0.57% | -0.63 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.119% | -10.4% | 2285 |
| NAV@2004-01-02 |  | 0.077% | -6.8% | 2167 |
| WTW@2004-01-02 | WW | -0.058% | 5.1% | 2257 |
| TEX@2004-01-02 | TEX | -0.056% | 4.9% | 2517 |
| HPQ@2004-01-02 | HPQ | -0.056% | 4.9% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.053% | -4.6% | 442 |
| NFLX@2004-01-02 | NFLX | 0.052% | -4.6% | 2294 |
| RCII@2004-01-02 | RCII | -0.051% | 4.5% | 2228 |
| LL@2007-11-09 | LL | -0.050% | 4.4% | 1683 |
| NIHD@2004-01-02 | NIHD | -0.050% | 4.4% | 383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00245 | 134.8% | 0.3297% | -2.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00562 | 51.7% | -0.2906% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00153 | 172.2% | -0.2639% | 2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00222 | 103.9% | 0.2309% | -2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00246 | 92.7% | 0.2284% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00169 | 130.0% | 0.2199% | -1.9% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | -0.00874 | 25.1% | -0.2198% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1684% | 1.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00257 | 61.9% | 0.1591% | -1.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00232 | 67.9% | 0.1575% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.32 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **50,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
